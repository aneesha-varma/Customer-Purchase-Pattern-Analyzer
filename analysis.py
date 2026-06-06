import pandas as pd

df = pd.read_csv("data/customer_purchase_data.csv")

print(df.head())

print("\nTotal Revenue:")
print(df["Total_Purchase_Value"].sum())

print("\nAverage Order Value:")
print(df["Total_Purchase_Value"].mean())

print("\nRevenue by City:")
print(df.groupby("City")["Total_Purchase_Value"].sum())