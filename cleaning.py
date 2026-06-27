import pandas as pd

# Load dataset
df = pd.read_csv("dataset/titanic.csv")

print("========== DATA PROFILING ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nSummary Statistics (Outlier Analysis):")
print(df.describe())

print("\n========== DATA CLEANING ==========")

# Remove duplicates
df = df.drop_duplicates()

# Fill missing Age values with median
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill missing Embarked values with mode
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Replace missing Cabin values
df["Cabin"] = df["Cabin"].fillna("Unknown")

# Standardize text
df["Sex"] = df["Sex"].str.lower()

# Feature Engineering
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 18, 35, 60, 100],
    labels=["Child", "Young Adult", "Adult", "Senior"]
)

print("\nCleaning Completed Successfully!")

# Save cleaned dataset
df.to_csv("output/cleaned_titanic.csv", index=False)

print("\nCleaned dataset saved to output/cleaned_titanic.csv")