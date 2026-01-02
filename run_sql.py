import sqlite3
import pandas as pd

conn = sqlite3.connect("fraud.db")

query1 = """
SELECT COUNT(*) AS Total_Transactions FROM transactions;
"""

query2 = """
SELECT COUNT(*) AS Fraud_Count
FROM transactions
WHERE IsFraud = 1;
"""

query3 = """
SELECT MerchantCategory, COUNT(*) AS Fraud_Count
FROM transactions
WHERE IsFraud = 1
GROUP BY MerchantCategory
ORDER BY Fraud_Count DESC;
"""

print("Total Transactions:")
print(pd.read_sql(query1, conn))

print("\nFraud Count:")
print(pd.read_sql(query2, conn))

print("\nFraud by Merchant Category:")
print(pd.read_sql(query3, conn))

conn.close()
