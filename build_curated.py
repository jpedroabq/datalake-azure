from pathlib import Path
import pandas as pd

INPUT_FILE = Path("clean/orders_clean.parquet")
OUTPUT_DIR = Path("curated")
OUTPUT_DIR.mkdir(exist_ok=True)

orders = pd.read_parquet(INPUT_FILE)

orders["purchase_month"] = orders["order_purchase_timestamp"].dt.to_period("M").astype(str)

summary = (
    orders.groupby("purchase_month", as_index=False)
    .agg(
        total_orders=("order_id", "nunique"),
        delayed_orders=("is_delayed", "sum"),
        average_delivery_days=("delivery_days", "mean"),
    )
)

summary["delay_rate"] = (
    summary["delayed_orders"] / summary["total_orders"]
).round(4)

summary["average_delivery_days"] = summary["average_delivery_days"].round(2)

summary.to_csv(OUTPUT_DIR / "orders_summary.csv", index=False)
summary.to_parquet(OUTPUT_DIR / "orders_summary.parquet", index=False)

print(summary.head().to_string(index=False))
print(f"Meses gerados: {len(summary)}")
print("Camada curated criada com sucesso.")
