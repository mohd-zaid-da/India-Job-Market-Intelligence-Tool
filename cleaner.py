import pandas as pd
import numpy as np
import re

df = pd.read_csv("data/raw_jobs.csv")

# Skills to detect — R is now whole-word only
SKILLS = [
    "Power BI", "SQL", "Python", "Excel", "Tableau",
    "Azure", "AWS", "Spark", "Machine Learning",
    "DAX", "Power Query", "MySQL", "PostgreSQL", "MongoDB"
]

def extract_skills(description):
    if pd.isna(description):
        return ""
    found = []
    for skill in SKILLS:
        # whole word match, case insensitive
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, description, re.IGNORECASE):
            found.append(skill)
    return ", ".join(found)

# Apply
df["skills_found"] = df["description"].apply(extract_skills)
df["skill_count"]  = df["skills_found"].apply(lambda x: len(x.split(",")) if x else 0)

# Clean salary
df["salary_min"] = pd.to_numeric(df["salary_min"], errors="coerce")
df["salary_max"] = pd.to_numeric(df["salary_max"], errors="coerce")
df["salary_avg"] = (df["salary_min"] + df["salary_max"]) / 2

# Clean date
df["created"] = pd.to_datetime(df["created"], errors="coerce")
df["month"]   = df["created"].dt.to_period("M").astype(str)

# Save
df.to_csv("data/clean_jobs.csv", index=False)
print("Done! clean_jobs.csv saved.")
print(f"\nShape: {df.shape}")
print(f"\nSample skills:\n{df['skills_found'].head(10)}")