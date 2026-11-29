import json, sys
sys.path.insert(0, "src")
from dataquality.core import make_dataset, profile
print(json.dumps({"synthetic_dataset_profile": profile(make_dataset())}, indent=2))
