import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

INPUT = "data/processed/cleaned_sales.csv"
OUT = "outputs/charts"
os.makedirs(OUT, exist_ok=True)

df = pd.read_csv(INPUT)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# KPIs
print("Total Sales:", round(df["Sales"].sum(), 2))
print("Orders:", df["InvoiceNo"].nunique() if "InvoiceNo" in df.columns else "N/A")
print("Customers:", df["CustomerID"].nunique() if "CustomerID" in df.columns else "N/A")
print("Products:", df["StockCode"].nunique() if "StockCode" in df.columns else "N/A")

# Monthly sales
monthly = df.set_index("InvoiceDate").resample("ME")["Sales"].sum()

plt.figure(figsize=(14, 6))
plt.plot(monthly.index, monthly.values)
plt.title("Monthly Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{OUT}/monthly_sales.png", dpi=300)
plt.close()

# Top products
if "Description" in df.columns:
    product_sales = df.groupby("Description")["Sales"].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(12, 7))
    product_sales.sort_values().plot(kind="barh")
    plt.title("Top 10 Products by Sales")
    plt.xlabel("Sales")
    plt.tight_layout()
    plt.savefig(f"{OUT}/top_products.png", dpi=300)
    plt.close()

# Country sales
if "Country" in df.columns:
    country_sales = df.groupby("Country")["Sales"].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(12, 6))
    country_sales.plot(kind="bar")
    plt.title("Top 10 Countries by Sales")
    plt.ylabel("Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{OUT}/country_sales.png", dpi=300)
    plt.close()

# Day-of-week sales
df["Day"] = df["InvoiceDate"].dt.day_name()
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
day_sales = df.groupby("Day")["Sales"].sum().reindex(days)

plt.figure(figsize=(10, 5))
day_sales.plot(kind="bar")
plt.title("Sales by Day of Week")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(f"{OUT}/sales_by_day.png", dpi=300)
plt.close()

# Monthly time series
monthly.rename("Sales").to_csv("data/processed/monthly_sales.csv")

print("EDA complete. Charts saved to outputs/charts/")
