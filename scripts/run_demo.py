from dataquality.core import load_adult, profile

if __name__ == "__main__":
    rep = profile(load_adult())
    print({k: rep[k] for k in ("passed", "n_rows", "n_issues", "duplicates", "missing_by_column")})
