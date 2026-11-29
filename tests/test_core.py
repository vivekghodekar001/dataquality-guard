from dataquality.core import make_dataset, profile

def test_planted_issues_found():
    rep = profile(make_dataset())
    assert rep["passed"] is False
    assert rep["duplicates"] == 1
    kinds = {i["issue"] for i in rep["issues"]}
    assert "missing_required" in kinds and "out_of_range" in kinds

def test_clean_dataset_passes():
    rows = [{"age": 30.0, "income": 50000.0, "city": "Pune"},
            {"age": 41.0, "income": 62000.0, "city": "Delhi"}]
    assert profile(rows)["passed"] is True
