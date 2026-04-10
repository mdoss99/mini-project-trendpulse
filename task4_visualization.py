import pandas as pd
import matplotlib.pyplot as plt
import os

print("Starting task 4...\n")

# load data
file = "data/trends_analysed.csv"
df = pd.read_csv(file)

# create folder
if not os.path.exists("outputs"):
    os.makedirs("outputs")

print("outputs folder ready\n")


# chart 1 
print("creating chart 1...")

top10 = df.sort_values("score", ascending=False).head(10)

plt.figure()
plt.barh(top10["title"], top10["score"])
plt.title("Top 10 Stories")
plt.xlabel("Score")

plt.tight_layout()
plt.savefig("outputs/chart1_top_stories.png")
plt.close()

print("chart1 saved")


# chart 2 
print("creating chart 2...")

counts = df["category"].value_counts()

plt.figure()
plt.bar(counts.index, counts.values)
plt.title("Stories per Category")
plt.xlabel("Category")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("outputs/chart2_categories.png")
plt.close()

print("chart2 saved")


# chart 3 
print("creating chart 3...")

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.figure()
plt.scatter(popular["score"], popular["num_comments"], label="Popular")
plt.scatter(not_popular["score"], not_popular["num_comments"], label="Non-Popular")

plt.title("Score vs Comments")
plt.xlabel("Score")
plt.ylabel("Comments")
plt.legend()

plt.tight_layout()
plt.savefig("outputs/chart3_scatter.png")
plt.close()

print("chart3 saved")


#  dashboard (bonus) 
print("creating dashboard...")

fig, axs = plt.subplots(1, 3, figsize=(15, 5))

axs[0].barh(top10["title"], top10["score"])
axs[0].set_title("Top Stories")

axs[1].bar(counts.index, counts.values)
axs[1].set_title("Categories")

axs[2].scatter(df["score"], df["num_comments"])
axs[2].set_title("Scatter")

plt.tight_layout()
plt.savefig("outputs/dashboard.png")
plt.close()

print("dashboard saved")


print("\nAll charts saved in outputs folder")