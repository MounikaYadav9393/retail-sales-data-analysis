import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("sales_data.csv")
df['revenue'] = df['price'] * df['quantity']

print(df.head())
print("\nTotal Revenue:", df['revenue'].sum())

category_sales = df.groupby('category')['revenue'].sum()
plt.figure()
category_sales.plot(kind='bar')
plt.title("Revenue by Category")
plt.savefig("outputs/category_sales.png")
plt.close()

product_sales = df.groupby('product')['revenue'].sum()
plt.figure()
product_sales.plot(kind='bar')
plt.title("Revenue by Product")
plt.xticks(rotation=45)
plt.savefig("outputs/product_sales.png")
plt.close()

df['date'] = pd.to_datetime(df['date'])
daily_sales = df.groupby('date')['revenue'].sum()
plt.figure()
daily_sales.plot()
plt.title("Daily Revenue Trend")
plt.savefig("outputs/daily_trend.png")
plt.close()

print("Graphs saved in outputs folder!")