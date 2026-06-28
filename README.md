🇮🇳 India Job Market Intelligence Tool

Analysing 500+ Data Analyst job postings across India using Python, SQL, MySQL, and Power BI.


📌 Project Overview
This end-to-end data analytics project scrapes, cleans, stores, and visualises real-time Data Analyst job postings from across India — surfacing actionable insights on in-demand skills, hiring locations, salary ranges, and contract types.
Built to answer one question: What does it actually take to get hired as a Data Analyst in India right now?

🔍 Key Findings

Power BI and SQL are the top-2 demanded skills, appearing in 80%+ of job postings
Most openings are concentrated in Bangalore, Mumbai, and Delhi NCR
Entry-level roles dominate the market, with a growing demand for Python + dashboard combinations
Contract and remote roles are rising among analytics-focused companies


🗂️ Project Pipeline
scraper.py → raw_jobs.csv → cleaner.py → clean_jobs.csv → loader.py → MySQL → analyzer.py → Power BI Dashboard
StageFileDescription1. Scrapescraper.pyFetches 500+ job postings from Adzuna Jobs API (India)2. Raw Dataraw_jobs.csvUnprocessed job records3. Cleancleaner.pyHandles nulls, standardises fields, removes duplicates4. Clean Dataclean_jobs.csvAnalysis-ready dataset5. Loadloader.pyIngests cleaned data into MySQL database6. Analyseanalyzer.pyRuns aggregations, skill frequency, salary analysis7. VisualiseDA-Job-dashboard.pbixPower BI dashboard with hiring trends & skill demand

🛠️ Tech Stack
ToolPurposePython (Pandas, Requests)Data scraping & cleaningMySQLStructured data storage & queryingPower BIInteractive dashboard & visualisationAdzuna Jobs APIData source for job postings

📊 Dashboard Highlights

Skill demand frequency chart (top 15 skills)
Job postings by city / state
Salary range distribution (min vs max)
Contract type breakdown (full-time, part-time, contract)
Hiring trend over time


📁 File Structure
India-Job-Market-Intelligence-Tool/
│
├── scraper.py              # Adzuna API scraper
├── cleaner.py              # Data cleaning pipeline
├── loader.py               # MySQL data loader
├── analyzer.py             # Analysis & aggregations
├── raw_jobs.csv            # Raw scraped data
├── clean_jobs.csv          # Cleaned dataset
├── DA-Job-dashboard.pbix   # Power BI dashboard
└── README.md

⚡ How to Run
1. Clone the repo
bashgit clone https://github.com/mohd-zaid-da/India-Job-Market-Intelligence-Tool.git
cd India-Job-Market-Intelligence-Tool
2. Install dependencies
bashpip install requests pandas
3. Set up your API credentials
Create a free account at adzuna.com/developers and replace in scraper.py:
pythonAPP_ID  = "your_app_id"
APP_KEY = "your_app_key"
4. Run the pipeline
bashpython scraper.py    # Fetch jobs → raw_jobs.csv
python cleaner.py    # Clean data → clean_jobs.csv
python loader.py     # Load into MySQL
python analyzer.py   # Run analysis
5. Open the dashboard
Open DA-Job-dashboard.pbix in Power BI Desktop and connect to your MySQL database.

🔐 Note on API Keys
The API credentials in this repo have been rotated. Never commit live keys — use a .env file:
pythonfrom dotenv import load_dotenv
import os
load_dotenv()
APP_ID  = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

👤 Author
Mohd Zaid — Data Analyst

LinkedIn · GitHub · mohd.zaid.da@gmail.com

Built as part of a portfolio of end-to-end data analytics projects focused on the Indian job market.
