import pandas as pd
import numpy as np

print("Starting task 3...\n")

# load data
file = "data/trends_clean.csv"
df = pd.read_csv(file)

print(f"Loaded data: {df.shape}\n")

print("First 5 rows:")
print(df.head())


# averages
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score  : {avg_score:,.0f}")
print(f"Average comments: {avg_comments:,.0f}")


# numpy stats
scores = df["score"].to_numpy()

print("\n--- NumPy Stats ---")

print(f"Mean score   : {np.mean(scores):,.0f}")
print(f"Median score : {np.median(scores):,.0f}")
print(f"Std deviation: {np.std(scores):,.0f}")
print(f"Max score    : {np.max(scores):,.0f}")
print(f"Min score    : {np.min(scores):,.0f}")


# category
top_cat = df["category"].value_counts().idxmax()
top_count = df["category"].value_counts().max()

print(f"\nMost stories in: {top_cat} ({top_count} stories)")


# most commented story
row = df.loc[df["num_comments"].idxmax()]

print(f"\nMost commented story: \"{row['title']}\" - {row['num_comments']:,.0f} comments")


# new columns
df["engagement"] = df["num_comments"] / (df["score"] + 1)
df["is_popular"] = df["score"] > avg_score


# save
output = "data/trends_analysed.csv"
df.to_csv(output, index=False)

print(f"\nSaved to {output}")