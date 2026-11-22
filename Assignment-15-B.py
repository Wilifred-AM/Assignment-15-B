import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (9, 5)

df = pd.read_csv("student_tea_snacks _1_.csv")   # rename to student_tea_snacks.csv if you prefer
df["tea_type"] = df["tea_type"].fillna("Not stated")   # blanks are meaningful, keep them visible

# Q1: Most preferred tea type
print("Q1 - Tea type counts:")
print(df["tea_type"].value_counts(), "\n")

# Q2: Average cups per day by gender
print("Q2 - Average cups per day by gender:")
print(df.groupby("gender")["cups_per_day"].agg(["count", "mean"]).round(2), "\n")

# Q3: Bar chart of snack choices
df["snack_choice"].value_counts().plot(kind="bar", color="steelblue")
plt.title("Snack choices")
plt.ylabel("Number of students")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Q4: Tea preference by age group
print("Q4 - Tea type by age group:")
print(pd.crosstab(df["age_group"], df["tea_type"]), "\n")
print("Q4 - Prefers tea, share answering Yes (row %):")
print(pd.crosstab(df["age_group"], df["prefers_tea"], normalize="index").round(3), "\n")

# Q5: Students who don't drink tea
print("Q5 - prefers_tea == 'No' :", (df["prefers_tea"] == "No").sum())
print("     cups_per_day == 0   :", (df["cups_per_day"] == 0).sum())