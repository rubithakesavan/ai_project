
import pandas as pd

# Create CSV file
data = """Name,Department,Attendance,Mark
Asha,CSE,90,88
Bala,CSE,80,76
Charan,ECE,,92
Divya,ECE,95,
Eshan,CSE,85,84
"""

with open("students1.csv", "w") as file:
    file.write(data)

# Load CSV file
filename = "students1.csv"
df = pd.read_csv(filename)

# Display Original Dataset
print("--- Original Dataset ---")
print(df)

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill Missing Values with Column Means
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)

df["Mark"] = df["Mark"].fillna(
    df["Mark"].mean()
)

# Remove Duplicate Records
df = df.drop_duplicates()

# Display Cleaned Dataset
print("\n--- Cleaned Dataset ---")
print(df)

# Descriptive Statistics
print("\n--- Descriptive Statistics ---")
print(df.describe())

# Department-wise Average Marks
print("\n--- Department-wise Average Marks ---")
print(df.groupby("Department")["Mark"].mean().round(2))

# EDA Summary
print("\n--- EDA Summary ---")
print("Highest Mark :", df["Mark"].max())
print("Lowest Mark :", df["Mark"].min())
print("Average Mark :", round(df["Mark"].mean(), 2))
print("Average Attendance :", round(df["Attendance"].mean(), 2))
