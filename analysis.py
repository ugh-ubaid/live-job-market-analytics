import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/jobs.csv")

# Total jobs
print("Total jobs collected:", len(df))

# Job titles count
title_counts = df["title"].value_counts()
print("\nJob Titles:\n", title_counts)

# Skills demand
skills = df["skills"].str.split(", ").explode()
skill_counts = skills.value_counts()
print("\nTop Skills:\n", skill_counts)

# ----- PLOTS -----

# Job roles chart
plt.figure(figsize=(6,4))
title_counts.plot(kind="bar")
plt.title("Job Role Demand")
plt.xlabel("Job Title")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("images/job_roles.png")
plt.show()

# Skills demand chart
plt.figure(figsize=(6,4))
skill_counts.plot(kind="bar")
plt.title("Skills Demand")
plt.xlabel("Skill")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("images/skills_demand.png")
plt.show()
