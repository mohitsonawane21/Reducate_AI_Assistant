
import pandas as pd
from pathlib import Path

BASE = Path(__file__).parent
INPUT = BASE / "university_scoring.csv"
OUTPUT = BASE / "final_university_ranking.csv"

df = pd.read_csv(INPUT)

criteria = {
    "AI_Research_30": 30,
    "Digital_Infrastructure_20": 20,
    "Industry_Innovation_20": 20,
    "Placements_15": 15,
    "Campus_Reach_10": 10,
    "Public_Evidence_5": 5,
}

# Check that every university has all six scores.
missing = df[list(criteria)].isna().any(axis=1)

if missing.any():
    print("Scoring is not complete yet.")
    print("Universities still requiring scores:")
    print(df.loc[missing, "University"].to_string(index=False))
    print("\nNo final ranking generated.")
    raise SystemExit(1)

# Validate score ranges.
for column, maximum in criteria.items():
    invalid = (df[column] < 0) | (df[column] > maximum)
    if invalid.any():
        raise ValueError(f"Invalid score in {column}. Maximum is {maximum}.")

df["Total_Score"] = df[list(criteria)].sum(axis=1)

df = df.sort_values(
    by="Total_Score",
    ascending=False
).reset_index(drop=True)

df.insert(0, "Rank", range(1, len(df) + 1))

df.to_csv(OUTPUT, index=False, encoding="utf-8-sig")

print("=" * 55)
print("AI-ENABLED CAMPUS READINESS RANKING")
print("=" * 55)
print(df[["Rank", "University", "Total_Score"]].to_string(index=False))
print("\nSaved:", OUTPUT)
