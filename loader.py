import pandas as pd
from sqlalchemy import create_engine

# Replace 'yourpassword' with your MySQL root password
engine = create_engine("mysql+mysqlconnector://root:zaid%40@localhost/india_jobs")

df = pd.read_csv("data/clean_jobs.csv")

# Keep only columns that match our table
cols = ["title", "company", "location", "salary_min", 
        "salary_max", "salary_avg", "category", 
        "contract_type", "skills_found", "skill_count", 
        "month", "created"]

df = df[cols]

df.to_sql("jobs", con=engine, if_exists="replace", index=False)
print(f"Done! {len(df)} rows loaded into MySQL.")