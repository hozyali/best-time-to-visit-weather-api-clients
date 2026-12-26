#!/usr/bin/env python3
"""Usage: RAPIDAPI_KEY=... python3 examples/best_month.py [place-slug]  (run from python/)"""
import json, sys
sys.path.insert(0, ".")
from best_time_to_visit import BestTimeToVisit
api = BestTimeToVisit()
print(json.dumps(api.best_time(sys.argv[1] if len(sys.argv) > 1 else "bali"), indent=2))
