"""Dataset validation gate, profiled on the real UCI Adult Census Income dataset."""
import urllib.request
import numpy as np

ADULT_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data"
COLUMNS = ["age", "workclass", "fnlwgt", "education", "education_num", "marital", "occupation",
           "relationship", "race", "sex", "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"]
NUMERIC_RANGES = {"age": (17, 90), "education_num": (1, 16), "hours_per_week": (1, 99),
                  "capital_gain": (0, 99999), "capital_loss": (0, 4356)}
REQUIRED = ["workclass", "occupation", "native_country"]

def parse_adult(text):
    rows = []
    for line in text.splitlines():
        p = [v.strip() for v in line.split(",")]
        if len(p) == 15: rows.append(dict(zip(COLUMNS, p)))
    return rows

def load_adult():
    req = urllib.request.Request(ADULT_URL, headers={"User-Agent": "Mozilla/5.0"})
    return parse_adult(urllib.request.urlopen(req, timeout=120).read().decode())

def profile(rows):
    issues = []; seen = set(); dup = 0
    for i, r in enumerate(rows):
        key = tuple(r.get(c, "") for c in COLUMNS)
        if key in seen: dup += 1
        seen.add(key)
        for c in REQUIRED:
            if r.get(c) in ("?", "", None): issues.append({"row": i, "column": c, "issue": "missing_required"})
        for c, (lo, hi) in NUMERIC_RANGES.items():
            try: v = float(r[c])
            except (ValueError, TypeError, KeyError):
                issues.append({"row": i, "column": c, "issue": "wrong_type"}); continue
            if v < lo or v > hi: issues.append({"row": i, "column": c, "issue": "out_of_range"})
    outliers = {}
    for c in NUMERIC_RANGES:
        vals = np.array([float(r[c]) for r in rows if str(r.get(c, "")).replace(".", "", 1).replace("-", "", 1).isdigit()])
        q1, q3 = np.quantile(vals, [0.25, 0.75]); iqr = q3 - q1
        outliers[c] = int(((vals < q1 - 1.5 * iqr) | (vals > q3 + 1.5 * iqr)).sum())
    return {"passed": len(issues) == 0 and dup == 0, "n_rows": len(rows), "n_issues": len(issues),
            "duplicates": dup, "iqr_outliers": outliers, "issues": issues,
            "missing_by_column": {c: sum(1 for r in rows if r.get(c) in ("?", "", None)) for c in REQUIRED}}
