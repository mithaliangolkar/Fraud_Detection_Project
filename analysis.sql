
SELECT MerchantCategory, COUNT(*) AS Fraud_Count
FROM transactions
WHERE IsFraud = 1
GROUP BY MerchantCategory;
