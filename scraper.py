import requests
import pandas as pd
import time

APP_ID  = "962b7ec2"
APP_KEY = "06b1f3069bcf72ff56fcd08381842c9e"

def fetch_jobs(keyword="data analyst", country="in", pages=10):
    all_jobs = []

    for page in range(1, pages + 1):
        url = f"https://api.adzuna.com/v1/api/jobs/{country}/search/{page}"

        params = {
            "app_id": APP_ID,
            "app_key": APP_KEY,
            "what": keyword,
            "results_per_page": 50,
            "content-type": "application/json"
        }

        response = requests.get(url, params=params)
        data = response.json()
        jobs = data.get("results", [])

        for job in jobs:
            all_jobs.append({
                "title":         job.get("title"),
                "company":       job.get("company", {}).get("display_name"),
                "location":      job.get("location", {}).get("display_name"),
                "salary_min":    job.get("salary_min"),
                "salary_max":    job.get("salary_max"),
                "description":   job.get("description"),
                "created":       job.get("created"),
                "category":      job.get("category", {}).get("label"),
                "contract_type": job.get("contract_type"),
            })

        print(f"Page {page} done — {len(jobs)} jobs fetched")
        time.sleep(1)

    return pd.DataFrame(all_jobs)

df = fetch_jobs(pages=10)
df.to_csv("data/raw_jobs.csv", index=False)
print(f"\nDone! Total jobs saved: {len(df)}")