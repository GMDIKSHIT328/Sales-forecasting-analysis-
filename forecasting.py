import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.statespace.sarimax import SARIMAX

warnings.filterwarnings("ignore")

INPUT = "data/processed/monthly_sales.csv"
OUT = "outputs/forecasts"
os.makedirs(OUT, exist_ok=True)

ts = pd.read_csv(INPUT)
ts["InvoiceDate"] = pd.to_datetime(ts["InvoiceDate"])
ts = ts.set_index("InvoiceDate").sort_index()["Sales"].asfreq("ME")

# Fill any missing months created by resampling.
ts = ts.interpolate(method="linear")

# Train/test split
split = int(len(ts) * 0.80)
train = ts.iloc[:split]
test = ts.iloc[split:]

# Baseline: last observed training value
baseline_pred = np.repeat(train.iloc[-1], len(test))
baseline_mae = mean_absolute_error(test, baseline_pred)
baseline_rmse = np.sqrt(mean_squared_error(test, baseline_pred))

# SARIMA
model = SARIMAX(
    train,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 12),
    enforce_stationarity=False,
    enforce_invertibility=False,
)
fit = model.fit(disp=False)

forecast = fit.get_forecast(steps=len(test))
pred = forecast.predicted_mean
ci = forecast.conf_int()

mae = mean_absolute_error(test, pred)
rmse = np.sqrt(mean_squared_error(test, pred))

# MAPE: exclude zero actuals
mask = test != 0
mape = np.mean(np.abs((test[mask] - pred[mask]) / test[mask])) * 100

metrics = pd.DataFrame({
    "Model": ["Naive Baseline", "SARIMA"],
    "MAE": [baseline_mae, mae],
    "RMSE": [baseline_rmse, rmse],
    "MAPE_percent": [np.nan, mape],
})
metrics.to_csv(f"{OUT}/model_metrics.csv", index=False)

print(metrics.to_string(index=False))

# Test forecast plot
plt.figure(figsize=(14, 6))
plt.plot(train.index, train, label="Training")
plt.plot(test.index, test, label="Actual")
plt.plot(test.index, pred, label="SARIMA Forecast")
plt.fill_between(test.index, ci.iloc[:, 0], ci.iloc[:, 1], alpha=0.2)
plt.title("Actual vs SARIMA Forecast")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig(f"{OUT}/actual_vs_forecast.png", dpi=300)
plt.close()

# Retrain on all historical data for future forecasting
final_model = SARIMAX(
    ts,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 12),
    enforce_stationarity=False,
    enforce_invertibility=False,
)
final_fit = final_model.fit(disp=False)

future = final_fit.get_forecast(steps=6)
future_mean = future.predicted_mean
future_ci = future.conf_int()

future_table = pd.DataFrame({
    "Date": future_mean.index,
    "Forecast_Sales": future_mean.values,
    "Lower_Bound": future_ci.iloc[:, 0].values,
    "Upper_Bound": future_ci.iloc[:, 1].values,
})
future_table.to_csv(f"{OUT}/future_sales_forecast.csv", index=False)

# Power BI-ready combined dataset
actual = ts.reset_index()
actual.columns = ["Date", "Sales"]
actual["Type"] = "Actual"

forecast_powerbi = future_table.rename(
    columns={"Forecast_Sales": "Sales"}
)[["Date", "Sales"]]
forecast_powerbi["Type"] = "Forecast"

combined = pd.concat([actual, forecast_powerbi], ignore_index=True)
combined.to_csv(f"{OUT}/sales_forecast_powerbi.csv", index=False)

# Future forecast plot
plt.figure(figsize=(14, 6))
plt.plot(ts.index, ts.values, label="Historical Sales")
plt.plot(future_mean.index, future_mean.values, label="Future Forecast")
plt.fill_between(
    future_mean.index,
    future_ci.iloc[:, 0],
    future_ci.iloc[:, 1],
    alpha=0.2,
)
plt.title("Future 6-Month Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.grid(True, alpha=0.2)
plt.tight_layout()
plt.savefig(f"{OUT}/future_forecast.png", dpi=300)
plt.close()

print("\nFuture forecast:")
print(future_table.to_string(index=False))
print(f"\nOutputs saved to {OUT}/")
