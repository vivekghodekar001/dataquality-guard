<p align="center"><img src="assets/banner.png" alt="dataquality-guard banner" width="100%"></p>

<h1 align="center">dataquality-guard</h1>

<p align="center"><strong>Bad data fails the build, not production.</strong></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/dataquality-guard/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://dataquality-guard.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://dataquality-guard.vercel.app">https://dataquality-guard.vercel.app</a></p>

dataquality-guard validates datasets against a declarative schema and profiles missing values, range violations, duplicates, and IQR outliers. It is run here on the real UCI Adult Census Income dataset (32,561 records), where it finds the source's genuine missing values.

## Dataset

**UCI Adult Census Income** — Real 1994 US Census records; '?' marks genuinely missing values in the source. Source: https://archive.ics.uci.edu/dataset/2/adult

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| Rows profiled | 32561 |
| Issues found | 4262 |
| Duplicate rows | 24 |
| Missing workclass / occupation / native_country | 1836 / 1843 / 583 |

## Features

- Schema checks: required, type, numeric ranges
- Exact-duplicate detection
- IQR outlier profiling per numeric column
- Web tool validates uploaded CSVs with issue filtering

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/dataquality-guard.git
cd dataquality-guard
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Limitations

Schema covers required/type/range rules; cross-field and freshness rules are out of scope.

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
