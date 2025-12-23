import pandas as pd
from datetime import datetime

data = [
    {"title": "Data Analyst", "company": "ABC Corp", "location": "Remote", "skills": "Python, SQL, Excel"},
    {"title": "Junior Data Analyst", "company": "XYZ Ltd", "location": "Bangalore", "skills": "Python, Power BI"},
    {"title": "Business Analyst", "company": "TechSoft", "location": "Delhi", "skills": "SQL, Excel"},
]

df = pd.DataFrame(data)
df["scrape_date"] = datetime.now().date()

df.to_csv("data/jobs.csv", index=False)

print("Job data collected successfully")
