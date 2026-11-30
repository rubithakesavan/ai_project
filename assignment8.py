
# Experiment 8: Data Cleaning and EDA
# Using Pandas, NumPy and Matplotlib

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Read CSV File

file_path = Path(__file__).resolve().parent / "students.csv"

df = pd.read_csv(file_path)

print("----- ORIGINAL DATASET -----")
print(df.head())

print("\nDataset Shape:", df.shape)

# 2. Standardize Column Names

df.columns = df.columns.str.strip().str.lower()

print("\nColumn Names:", df.columns.tolist())

# 3. Check Missing Values

print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# 4. Check Duplicate Records

print("\nDuplicate Records:", df.duplicated().sum())

# 5. Handle Missing Numerical Values

num_cols = df.select_dtypes(include=np.number).columns

for col in num_cols:
    median_value = df[col].median()

    if pd.notna(median_value):
        df[col] = df[col].fillna(median_value)

# 6. Handle Missing Categorical Values

cat_cols = df.select_dtypes(include="object").columns

for col in cat_cols:
    mode_value = df[col].mode()

    if not mode_value.empty:
        df[col] = df[col].fillna(mode_value[0])
    else:
        df[col] = df[col].fillna("Unknown")

# 7. Remove Duplicate Records

df = df.drop_duplicates()

# 8. Convert Mark Column into Numeric

df["mark"] = pd.to_numeric(df["mark"], errors="coerce")

if df["mark"].notna().sum() == 0:
    raise ValueError("Mark column does not contain valid numbers.")

df["mark"] = df["mark"].fillna(df["mark"].median())

# 9. Calculate Average Score

# Only one score column is available in this CSV.
# Therefore, mark is used as the average score.

df["Average_Score"] = df["mark"]

# 10. Classify Student Performance

df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-np.inf, 50, 70, 85, np.inf],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ]
)

# 11. Display Cleaned Dataset

print("\n----- CLEANED DATASET -----")
print(df.head(10))

print("\nCleaned Dataset Shape:", df.shape)

# 12. Statistical Analysis

print("\n----- STATISTICAL SUMMARY -----")
print(df.describe().round(2))

# 13. Department-wise Analysis

dept_analysis = df.groupby(
    "department"
)["mark"].mean()

print("\n----- DEPARTMENT-WISE AVERAGE -----")
print(dept_analysis.round(2))

# 14. Performance Distribution

print("\n----- PERFORMANCE DISTRIBUTION -----")

performance_count = df["Performance"].value_counts(
    sort=False
)

print(performance_count)

# 15. Visualization 1:
# Department-wise Average Score

plt.figure(figsize=(8, 5))

dept_analysis.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)

plt.title("Department-wise Average Score")
plt.xlabel("Department")
plt.ylabel("Average Mark")

plt.xticks(rotation=0)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()
plt.show()

# 16. Visualization 2:
# Student Performance Distribution

plt.figure(figsize=(8, 5))

performance_count.plot(
    kind="bar",
    color="orange",
    edgecolor="black"
)

plt.title("Student Performance Distribution")
plt.xlabel("Performance Category")
plt.ylabel("Number of Students")

plt.xticks(rotation=15)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()
plt.show()

# 17. Completion Message

print("\nData Cleaning and EDA Completed Successfully!")

