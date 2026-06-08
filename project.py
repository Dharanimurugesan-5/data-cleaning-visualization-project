import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("loan_dataset.csv")

# -------------------------
# Missing Values Before Cleaning
# -------------------------
print("Missing Values Before Cleaning:")
print(df.isnull().sum())

# -------------------------
# Data Cleaning
# -------------------------
df["Gender"] = df["Gender"].fillna(df["Gender"].mode()[0])
df["Married"] = df["Married"].fillna(df["Married"].mode()[0])
df["Dependents"] = df["Dependents"].fillna(df["Dependents"].mode()[0])
df["Self_Employed"] = df["Self_Employed"].fillna(df["Self_Employed"].mode()[0])

df["LoanAmount"] = df["LoanAmount"].fillna(df["LoanAmount"].median())
df["Loan_Amount_Term"] = df["Loan_Amount_Term"].fillna(df["Loan_Amount_Term"].median())
df["Credit_History"] = df["Credit_History"].fillna(df["Credit_History"].mode()[0])

# -------------------------
# Missing Values After Cleaning
# -------------------------
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -------------------------
# Duplicate Check
# -------------------------
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# -------------------------
# Chart 1: Gender Distribution
# -------------------------
plt.figure(figsize=(6,4))
df["Gender"].value_counts().plot(kind="bar")
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.savefig("charts/gender_distribution.png")
plt.show()

# -------------------------
# Chart 2: Loan Status Distribution
# -------------------------
plt.figure(figsize=(6,4))
df["Loan_Status"].value_counts().plot(kind="bar")
plt.title("Loan Status Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Count")
plt.savefig("charts/loan_status_bar.png")
plt.show()

# -------------------------
# Chart 3: Loan Status Percentage
# -------------------------
plt.figure(figsize=(6,6))
df["Loan_Status"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Loan Status Percentage")
plt.ylabel("")
plt.savefig("charts/loan_status_pie.png")
plt.show()

print("\nCharts saved successfully!")
