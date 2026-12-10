# Dataset Train Only Standardization Workbench

**GOVIND AI LABS — Govind Singh Kushwah**

Fit numeric feature mean and population scale on fictional training rows, then apply the unchanged transformation to evaluation rows.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Small finite numeric matrices; zero-variance training columns use scale one. Rejects missing and nonfinite values. No model training or automatic preprocessing; evaluation rows never influence fitting.

## Research Context and Attribution

- [jijunhao/SyntheticResumeData](https://github.com/jijunhao/SyntheticResumeData) — register #60, reported license: Apache-2.0; research reference only.
- [Avature/jobresqa-benchmark](https://github.com/Avature/jobresqa-benchmark) — register #62, reported license: NOASSERTION; research reference only.
- [fairlearn/fairlearn](https://github.com/fairlearn/fairlearn) — register #66, reported license: MIT; research reference only.

Independently written with AI assistance. No upstream source, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
