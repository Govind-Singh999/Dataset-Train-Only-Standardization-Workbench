import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

def example(): return json.loads(Path('examples/input.json').read_text(encoding='utf-8'))

class Tests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(analyze(example())['means'],[2,5])
    def test_scale(self):
        self.assertEqual(analyze(example())['scales'],[1,1])
    def test_transform(self):
        self.assertEqual(analyze(example())['evaluation'],[[3,2]])
    def test_no_leakage(self):
        p=example(); p['evaluation']=[[999,999]]; self.assertEqual(analyze(p)['means'],[2,5])
    def test_population(self):
        p={'features':['a'],'train':[[0],[4]],'evaluation':[[4]]}; self.assertEqual(analyze(p)['scales'],[2])
    def test_empty_train(self):
        p=example(); p['train']=[]
        with self.assertRaises(ValueError): analyze(p)
    def test_ragged(self):
        p=example(); p['evaluation']=[[1]]
        with self.assertRaises(ValueError): analyze(p)
    def test_nonfinite(self):
        p=example(); p['train']=[[float('nan'),1]]
        with self.assertRaises(ValueError): analyze(p)
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,encoding='utf-8',env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text(encoding='utf-8')))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
