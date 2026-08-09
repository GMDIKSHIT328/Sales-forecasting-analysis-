import os
import pandas as pd

RAW_XLSX = "data/raw/OnlineRetail.xlsx"
RAW_CSV = "data/raw/OnlineRetail.csv"
OUTPUT = "data/processed/cleaned_sales.csv"

os.makedirs("data/processed", exist_ok=True)

if os.path.exists(RAW_XLSX):
    df = pd.read_excel(RAW_XLSX)
elif os.path.exists(RAW_CSV):
    df = pd.read_csv(RAW_CSV, encoding="ISO-8859-1")
else:
    raise FileNotFoundError(
        "Place OnlineRetail.xlsx or OnlineRetail.csv in data/raw/"
    )

print("Original shape:", df.shape)
print("\nColumns:", list(df.columns))
print("\nMissing values:\n", df.isna().sum())

df = df.drop_duplicates()

# CustomerID is optional for forecasting, but retained when available.
if "InvoiceDate" not in df.columns:
    raise ValueError("InvoiceDate column not found.")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df = df.dropna(subset=["InvoiceDate", "Quantity", "UnitPrice"])

# Remove cancelled invoices where invoice number starts with C.
if "InvoiceNo" in df.columns:
    df = df[
        ~df["InvoiceNo"].astype(str).str.upper().str.startswith("C")
    ]

df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

df["Sales"] = df["Quantity"] * df["UnitPrice"]

df = df.reset_index(drop=True)
df.to_csv(OUTPUT, index=False)

print("\nCleaned shape:", df.shape)
print("Total sales:", round(df["Sales"].sum(), 2))
print("Saved:", OUTPUT)
