"""Fit numeric feature mean and population scale on fictional training rows, then apply the unchanged transformation to evaluation rows."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x


def rows(x, limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def ident(s):
    require(isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_.:-]{1,128}',s)), 'invalid identifier')
    return s


def integer(x, low=0, high=10**12):
    require(type(x) is int and low<=x<=high, 'invalid integer')
    return x


def unique_pairs(pairs):
    d={}
    for k,v in pairs:
        require(k not in d, 'duplicate JSON key')
        d[k]=v
    return d


def reject_constant(value):
    raise ValueError('nonfinite JSON constant')


def parse_json(text):
    return json.loads(text, object_pairs_hook=unique_pairs, parse_constant=reject_constant)

def matrix(x,n):
    out=[]
    for r in rows(x,10000):
        require(isinstance(r,list) and len(r)==n and all(type(v) in (int,float) and -1e12<=v<=1e12 for v in r)); out.append(r)
    return out

def analyze(p):
    fields(p,'features train evaluation'); features=[ident(x) for x in rows(p['features'],100)]; n=len(features); require(n>0 and len(set(features))==n); train=matrix(p['train'],n); ev=matrix(p['evaluation'],n); require(bool(train)); means=[math.fsum(r[i] for r in train)/len(train) for i in range(n)]; scales=[math.sqrt(math.fsum((r[i]-means[i])**2 for r in train)/len(train)) or 1.0 for i in range(n)]
    return {'features':features,'means':means,'scales':scales,'evaluation': [[(r[i]-means[i])/scales[i] for i in range(n)] for r in ev]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(parse_json(data)),indent=2,allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
