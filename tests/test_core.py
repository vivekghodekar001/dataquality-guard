from dataquality.core import parse_adult, profile

ROW = "39, State-gov, 77516, Bachelors, 13, Never-married, Adm-clerical, Not-in-family, White, Male, 2174, 0, 40, United-States, <=50K"

def test_parse_and_clean_passes():
    rows = parse_adult(ROW)
    assert len(rows) == 1 and profile(rows)["passed"] is True

def test_missing_and_duplicate_detected():
    bad = ROW.replace("Adm-clerical", "?")
    rows = parse_adult("\n".join([bad, bad]))
    rep = profile(rows)
    assert rep["passed"] is False and rep["duplicates"] == 1
    assert rep["missing_by_column"]["occupation"] == 2
