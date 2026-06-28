import pandas as pd
from collections import Counter

df = pd.read_csv("data/clean_jobs.csv")

all_skills = []
for s in df["skills_found"].dropna():
    if s:
        all_skills.extend([x.strip() for x in s.split(",")])

skill_counts = Counter(all_skills)
print("\nTop Skills in India Data Analyst Jobs:\n")
for skill, count in skill_counts.most_common():
    pct = round(count / len(df) * 100, 1)
    print(f"{skill:<20} {count} jobs  ({pct}%)")