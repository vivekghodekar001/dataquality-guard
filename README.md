# dataquality-guard

**Dataset validation with a pass/fail report — schema checks, missing-value and range profiling, duplicate detection, and IQR outliers.**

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
git clone <this-repo-url>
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
