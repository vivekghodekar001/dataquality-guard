<table align="center"><tr><td><img src="assets/logo.webp" alt="dataquality-guard logo" width="96"></td><td>

# dataquality-guard

**Bad data fails the build, not production.**

</td></tr></table>

<p align="center"><img src="assets/banner.png" alt="dataquality-guard banner" width="100%"></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/dataquality-guard/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://dataquality-guard.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://dataquality-guard.vercel.app">https://dataquality-guard.vercel.app</a></p>

## Overview

A dataset validation gate that profiles real census data and fails the build on missing values, duplicates and schema violations. On the UCI Adult Census extract it surfaces 4,262 genuine issues — the source data's own missing values, caught before they reach a model.

## Highlights

- Required-field, type, range and duplicate checks
- 4,262 real issues found in 32,561 census records
- Missing-by-column profiling
- Browser CSV validator for your own files
- Input-first: upload or paste a CSV and choose required columns

## Architecture

```mermaid
flowchart LR
  A[Dataset] --> B[Schema checks]
  B --> C[Issue report]
  C --> D{Pass?}
  D -->|no| E[Fail the build]
  D -->|yes| F[Ship to training]
```

## Dataset

| Field | Value |
| --- | --- |
| Name | UCI Adult Census Income |
| Source | https://archive.ics.uci.edu/dataset/2/adult |
| Size | 32561 |
| Notes | Real 1994 US Census records; '?' marks genuinely missing values in the source. |

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| Records profiled | 32561 |
| Issues found | 4262 |
| Duplicates | 24 |
| Verdict | FAILED (missing values in source) |

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/dataquality-guard.git
cd dataquality-guard
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage

```python
from dataquality.core import validate_dataset
report = validate_dataset(rows)
assert report["passed"], report["issues"][:5]
```

## Project structure

```text
dataquality-guard/
├── src/dataquality/        # core logic (dataset loaders, models, evaluation)
├── scripts/run_demo.py    # end-to-end demo on the real dataset
├── tests/test_core.py     # offline unit tests (no network)
├── index.html             # live interactive demo
├── assets/                # logo + banner
└── Dockerfile             # containerized run
```

## Design

The live demo uses a **Bento data-operations center with clay cards** interface: a compact tabbed app shell (tool first, results and methods one tap away) so the working tool fits the viewport with minimal scrolling.

## Limitations

Rule-based checks; statistical drift and label quality need dedicated tooling (see driftwatch-ml).

## Roadmap

- Expand automated tests around edge cases
- Add dataset versioning notes when upstream data changes
- Benchmark against one additional baseline

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
