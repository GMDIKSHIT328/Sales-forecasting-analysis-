# Sales Forecasting & Business Analytics

An end-to-end Data Analyst portfolio project using Python, SQL, SARIMA time-series forecasting, and Power BI.

## Objective
Analyze historical retail transactions, identify sales trends and seasonality, forecast future sales, evaluate forecast accuracy, and communicate business insights through a dashboard.

## Tech Stack
- Python: Pandas, NumPy, Matplotlib, Seaborn
- Forecasting: Statsmodels SARIMA
- Evaluation: MAE, RMSE, MAPE
- SQL: MySQL/PostgreSQL-compatible analytical queries
- BI: Power BI
- Development: Jupyter Notebook / VS Code

## Dataset
This repository expects the UCI/Online Retail-style dataset with columns:
`InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country`

Place the original file at:
`data/raw/OnlineRetail.xlsx`

Do not commit large/raw datasets if licensing or GitHub size limits make that inappropriate.

## Project Workflow
1. Load and inspect raw transactions
2. Clean missing/duplicate/invalid records
3. Remove cancelled transactions
4. Create `Sales = Quantity * UnitPrice`
5. Perform exploratory data analysis
6. Aggregate sales to monthly time series
7. Split historical data into train/test periods
8. Build a naive baseline
9. Train and evaluate a SARIMA model
10. Forecast future months
11. Export forecast data for Power BI
12. Build a business dashboard

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Put the dataset in
`data/raw/OnlineRetail.xlsx`

### 3. Run cleaning
```bash
python scripts/data_cleaning.py
```

### 4. Run EDA
```bash
python scripts/eda.py
```

### 5. Run forecasting
```bash
python scripts/forecasting.py
```

Generated outputs will be placed under `outputs/`.

## Suggested Power BI Dashboard
- Total Sales
- Total Orders
- Total Customers
- Forecasted Sales
- Actual vs Forecast line chart
- Monthly sales trend
- Top products
- Country sales
- Year/month/country slicers

## Important
The numerical findings and forecast accuracy shown in a resume should be calculated from the actual dataset after running the project. Do not use invented metrics.
