import pandas as pd

df = pd.read_csv("data/jobs.csv")

print("Total jobs collected:", len(df))
print("\nJob titles:")
print(df["title"].value_counts())

print("\nTop skills demand:")
print(df["skills"].str.split(", ").explode().value_counts())
