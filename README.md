<p align="center"><img src="assets/banner.png" alt="dataquality-guard banner" width="100%"></p>

<h1 align="center">dataquality-guard</h1>
<p align="center"><b>Dataset validation with a pass/fail report — schema checks, missing-value and range profiling, duplicate detection, and IQR outliers.</b></p>

<p align="center">
  <a href="https://github.com/vivekghodekar001/dataquality-guard/actions/workflows/ci.yml"><img src="https://github.com/vivekghodekar001/dataquality-guard/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <a href="https://dataquality-guard.vercel.app"><img src="https://img.shields.io/badge/demo-live-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <b>Live demo:</b> <a href="https://dataquality-guard.vercel.app">https://dataquality-guard.vercel.app</a></p>

## Features
- Declarative schema: required fields, types, and numeric ranges
- Row-level issue list (missing required, wrong type, out of range)
- Exact-duplicate row detection and per-column IQR outlier counts
- Single `passed` verdict for CI-style data gates

## Architecture
```text
rows + schema ─► per-row checks ─► issues[]
              ├─► duplicate scan ─► duplicates
              └─► IQR profiling ─► outliers per column
                                          │
                              pass/fail report (JSON) ◄─┘
```

## Quickstart
```bash
git clone https://github.com/vivekghodekar001/dataquality-guard.git
cd dataquality-guard
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage
```python
from dataquality.core import profile
profile(rows)  # -> {"passed": bool, "n_issues": ..., "issues": [...], ...}
```

## Results (measured)
Synthetic 200-row dataset with 5 deliberately planted issues (seed 4):

| Check | Result |
|---|---|
| Passed | false |
| Issues found | 4 (2 missing-required, 2 out-of-range) |
| Duplicate rows | 1 |
| IQR outliers | age: 1, income: 0 |

Tests: 2 passed (including a clean dataset that passes).

## Limitations
- In-memory list-of-dicts input; no streaming or database connectors
- Schema covers required/type/range only — no cross-field or freshness rules
- IQR outliers are reported, not treated as failures by default

## Roadmap
- CSV/Parquet loaders and column-level missing-rate thresholds
- Cross-field rules (e.g., start_date ≤ end_date)
- HTML/JSON report export for CI artifacts

## Tech stack
Python, NumPy, pytest. MIT license.

---

<p align="right"><sub>Demo project · synthetic/bundled data · metrics measured from local runs</sub></p>
