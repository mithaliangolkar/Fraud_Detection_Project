import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("transactions.csv")

# Basic checks
print("Dataset Info:")
print(df.info())

# Summary statistics
print("\nSummary:")
print(df.describe())

# Fraud count
fraud_count = df[df["IsFraud"] == 1].shape[0]
print(f"\nTotal Fraud Transactions: {fraud_count}")

# Distribution plot
plt.hist(df["TransactionAmount"], bins=30)
plt.title("Transaction Amount Distribution")
plt.xlabel("Amount")
plt.ylabel("Frequency")
plt.show()

# IQR Outlier Detection
Q1 = df["TransactionAmount"].quantile(0.25)
Q3 = df["TransactionAmount"].quantile(0.75)
IQR = Q3 - Q1

upper_limit = Q3 + 1.5 * IQR

df["Suspicious"] = df["TransactionAmount"] > upper_limit

# Show suspicious transactions
print("\nSuspicious Transactions:")
print(df[df["Suspicious"] == True])

# Fraud vs Suspicious comparison
comparison = df.groupby("Suspicious")["IsFraud"].count()
print("\nFraud vs Suspicious Summary:")
print(comparison)
