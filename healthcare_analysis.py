import pandas as pd
from pathlib import Path

# Load healthcare dataset
file_path = Path(__file__).parent / "healthcare_dataset.csv"
df = pd.read_csv(file_path)

# Display first 5 records
print(df.head())

# Dataset dimensions
print("Total records:", df.shape[0])
print("Total columns:", df.shape[1])

# Check column names
print(df.columns.tolist())

# Check missing values
print(df.isnull().sum())

# Check duplicate records
print("Duplicates:", df.duplicated().sum())

# Data Cleaning

# Remove duplicate records
df = df.drop_duplicates().copy()

# Standardize patient names
df["Name"] = df["Name"].str.strip().str.title()

# Convert date columns
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])

# Calculate length of hospital stay
df["Length of Stay"] = (
    df["Discharge Date"] - df["Date of Admission"]
).dt.days

# Check cleaned dataset
print("Cleaned dataset shape:", df.shape)
print("Remaining duplicates:", df.duplicated().sum())

# Save cleaned dataset
df.to_csv(file_path.parent / "cleaned_healthcare_dataset.csv", index=False)

print("Data cleaning completed successfully!")

# Exploratory Data Analysis

print("\n--- Healthcare KPIs ---")

print("Total Records:", len(df))

print("Average Patient Age:", round(df["Age"].mean(), 2))

print("Average Length of Stay:", round(df["Length of Stay"].mean(), 2))

print("Total Billing Amount:", round(df["Billing Amount"].sum(), 2))

print("\n--- Medical Conditions ---")
print(df["Medical Condition"].value_counts())

print("\n--- Gender Distribution ---")
print(df["Gender"].value_counts())

print("\n--- Admission Types ---")
print(df["Admission Type"].value_counts())

print("\n--- Insurance Providers ---")
print(df["Insurance Provider"].value_counts())

print("\n--- Top 10 Hospitals ---")
print(df["Hospital"].value_counts().head(10))


# Data Visualization
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))

df["Medical Condition"].value_counts().plot(
    kind="bar",
    color="steelblue"
)

plt.title("Patient Records by Medical Condition")
plt.xlabel("Medical Condition")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    file_path.parent / "medical_conditions.png",
    dpi=300
)

plt.show()


# Gender Distribution Chart

plt.figure(figsize=(7, 7))

df["Gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    colors=["#3498db", "#e91e63"],
    startangle=90
)

plt.title("Patient Records by Gender")
plt.ylabel("")
plt.tight_layout()

plt.savefig(
    file_path.parent / "gender_distribution.png",
    dpi=300
)

plt.show()


# Patient Age Distribution

plt.figure(figsize=(10, 6))

plt.hist(
    df["Age"],
    bins=15,
    color="teal",
    edgecolor="black"
)

plt.title("Patient Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig(
    file_path.parent / "age_distribution.png",
    dpi=300
)

plt.show()


# Admission Type Analysis

plt.figure(figsize=(8, 6))

df["Admission Type"].value_counts().plot(
    kind="bar",
    color="steelblue"
)

plt.title("Patient Records by Admission Type")
plt.xlabel("Admission Type")
plt.ylabel("Number of Records")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    file_path.parent / "admission_types.png",
    dpi=300
)

plt.show()

# Average Billing Amount by Medical Condition

plt.figure(figsize=(10, 6))

df.groupby("Medical Condition")["Billing Amount"].mean().sort_values(ascending=False).plot(
    kind="bar",
    color="seagreen"
)

plt.title("Average Billing Amount by Medical Condition")
plt.xlabel("Medical Condition")
plt.ylabel("Average Billing Amount ($)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    file_path.parent / "billing_analysis.png",
    dpi=300
)

plt.show()


# Average Hospital Stay by Medical Condition

df["Length of Stay"] = (
    pd.to_datetime(df["Discharge Date"]) -
    pd.to_datetime(df["Date of Admission"])
).dt.days

plt.figure(figsize=(10, 6))

df.groupby("Medical Condition")["Length of Stay"].mean().sort_values(ascending=False).plot(
    kind="bar",
    color="purple"
)

plt.title("Average Hospital Stay by Medical Condition")
plt.xlabel("Medical Condition")
plt.ylabel("Average Length of Stay (Days)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    file_path.parent / "hospital_stay_analysis.png",
    dpi=300
)

plt.show()


# Insurance Provider Analysis

plt.figure(figsize=(10, 6))

df["Insurance Provider"].value_counts().plot(
    kind="bar",
    color="teal"
)

plt.title("Patient Records by Insurance Provider")
plt.xlabel("Insurance Provider")
plt.ylabel("Number of Records")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    file_path.parent / "insurance_provider_analysis.png",
    dpi=300
)

plt.show()