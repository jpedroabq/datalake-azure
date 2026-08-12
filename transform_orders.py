from pathlib import Path
import pandas as pd

INPUT_FILE = Path("sample/olist_orders_sample.csv")
OUTPUT_DIR = Path("clean")
OUTPUT_DIR.mkdir(exist_ok=True)

print(f"Lendo: {INPUT_FILE}")
df = pd.read_csv(INPUT_FILE)

# Converte colunas de data; valores inválidos ficam vazios
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]

for column in date_columns:
    if column in df.columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

# Remove pedidos repetidos usando o identificador do pedido
df = df.drop_duplicates(subset=["order_id"])

# Calcula quantos dias o pedido levou para ser entregue
df["delivery_days"] = (
    df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
).dt.total_seconds() / 86400

df["delivery_days"] = df["delivery_days"].round(2)

# True quando a entrega ocorreu depois da data estimada
df["is_delayed"] = (
    df["order_delivered_customer_date"]
    > df["order_estimated_delivery_date"]
).fillna(False)

# Salva a camada clean
df.to_csv(OUTPUT_DIR / "orders_clean.csv", index=False, date_format="%Y-%m-%d %H:%M:%S")
df.to_parquet(OUTPUT_DIR / "orders_clean.parquet", index=False)

print(f"Linhas processadas: {len(df)}")
print(f"Arquivos criados em: {OUTPUT_DIR.resolve()}")
print("Transformação concluída com sucesso.")
