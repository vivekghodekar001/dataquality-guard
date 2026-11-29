import numpy as np

SCHEMA = {"age": {"type": "number", "min": 0, "max": 120, "required": True},
          "income": {"type": "number", "min": 0, "max": 1000000, "required": True},
          "city": {"type": "string", "required": True}}

def make_dataset(n=200, seed=4):
    # Synthetic dataset with deliberately planted quality issues.
    rng = np.random.default_rng(seed)
    cities = ["Pune", "Mumbai", "Delhi", "Bengaluru"]
    rows = [{"age": float(rng.integers(18, 80)), "income": float(rng.integers(20000, 90000)),
             "city": cities[i % 4]} for i in range(n)]
    rows[3]["age"] = None                 # missing value
    rows[7]["income"] = -500.0            # out of range
    rows[11]["age"] = 250.0               # out of range / outlier
    rows[20] = dict(rows[19])             # duplicate row
    rows[31]["city"] = ""                 # empty string
    return rows

def profile(rows, schema=SCHEMA):
    issues = []
    seen = set(); duplicates = 0
    for i, row in enumerate(rows):
        key = tuple(sorted((k, str(v)) for k, v in row.items()))
        if key in seen: duplicates += 1
        seen.add(key)
        for col, rule in schema.items():
            val = row.get(col)
            if rule.get("required") and (val is None or val == ""):
                issues.append({"row": i, "column": col, "issue": "missing_required"})
                continue
            if rule["type"] == "number" and val is not None:
                if not isinstance(val, (int, float)):
                    issues.append({"row": i, "column": col, "issue": "wrong_type"})
                elif val < rule["min"] or val > rule["max"]:
                    issues.append({"row": i, "column": col, "issue": "out_of_range"})
    outliers = {}
    for col, rule in schema.items():
        if rule["type"] != "number": continue
        vals = np.array([r[col] for r in rows if isinstance(r.get(col), (int, float))])
        q1, q3 = np.percentile(vals, [25, 75]); iqr = q3 - q1
        outliers[col] = int(((vals < q1 - 1.5 * iqr) | (vals > q3 + 1.5 * iqr)).sum())
    passed = len(issues) == 0 and duplicates == 0
    return {"passed": passed, "n_rows": len(rows), "n_issues": len(issues),
            "duplicates": duplicates, "iqr_outliers": outliers, "issues": issues}
