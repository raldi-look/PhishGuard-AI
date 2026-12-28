# PhishGuard AI — Phishing Detection

An offline URL-triage prototype combining interpretable lexical indicators and a logistic regression classifier trained on labeled synthetic examples. Includes single and batch analysis.

## Getting started

Requires Python 3.10+.

```bash
python -m venv .venv
# Activate the virtual environment before installing dependencies.
python -m pip install -r requirements.txt
python phishguard.py https://example.com
python phishguard.py --batch examples/urls.txt
```

## Verification

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

## Scope

Demo model trained on synthetic data; scores are not calibrated and cannot establish whether a URL is safe. URLs are parsed locally, never visited.
