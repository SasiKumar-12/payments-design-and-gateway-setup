import json
import pandas as pd
from datetime import datetime

# 1. Load your existing match data
# Replace with your actual match output (CSV/JSON/DB query)
matches = pd.read_csv("data/matches.csv")  
# expected columns example: user_id, item_id, match_score, was_successful (1/0)

# 2. Compute baseline quality metrics
precision_at_k = matches.groupby("user_id").apply(
    lambda x: x.sort_values("match_score", ascending=False).head(5)["was_successful"].mean()
).mean()

avg_match_score = matches["match_score"].mean()
success_rate = matches["was_successful"].mean()

baseline = {
    "date_recorded": datetime.now().isoformat(),
    "avg_match_score": round(avg_match_score, 4),
    "precision_at_5": round(precision_at_k, 4),
    "success_rate": round(success_rate, 4),
    "total_matches_evaluated": len(matches),
}

print(json.dumps(baseline, indent=2))

# 3. Save it so you can compare against it later
with open("tasks/task6_baseline/baseline_metrics.json", "w") as f:
    json.dump(baseline, f, indent=2)