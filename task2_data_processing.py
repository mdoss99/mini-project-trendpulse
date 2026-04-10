import pandas as pd

print("Starting task 2...\n")

# load file
file = "data/trends_20260406.json"

df = pd.read_json(file)

print(f"Loaded {len(df)} stories from {file}\n")


# remove duplicates
df = df.drop_duplicates(subset="post_id")
print("After removing duplicates:", len(df))


# remove null values
df = df.dropna(subset=["post_id", "title", "score"])
print("After removing nulls:", len(df))


# convert types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)


# remove low scores
df = df[df["score"] >= 5]
print("After removing low scores:", len(df))


# clean title
df["title"] = df["title"].str.strip()


# save csv
output = "data/trends_clean.csv"
df.to_csv(output, index=False)

print(f"\nSaved {len(df)} rows to {output}\n")


# category count
print("Stories per category:")

counts = df["category"].value_counts()

for cat in counts.index:
    print(f"{cat:<15}{counts[cat]}")