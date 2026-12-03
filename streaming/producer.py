import json
import time
import random
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
from kafka import KafkaProducer

PROJECT_ROOT = Path.home() / "RetailSparkProject"

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "clean_sales_v2.parquet"
)

df = pd.read_parquet(
    DATA_PATH,
    columns=[
        "Invoice",
        "StockCode",
        "Description",
        "Quantity",
        "Price",
        "Country"
    ]
)

records = df.sample(
    n=10000,
    random_state=42
).to_dict("records")

producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda v: json.dumps(
        v, ensure_ascii=False
    ).encode("utf-8"),
    acks="all"
)

print("Kafka Producer başlatıldı.")
print("Satış kayıtları gönderiliyor...")

try:
    while True:

        row = random.choice(records)

        event = {
            "Invoice": str(row["Invoice"]),
            "StockCode": str(row["StockCode"]),
            "Description": str(row["Description"]),
            "Quantity": int(row["Quantity"]),
            "Price": float(row["Price"]),
            "Country": str(row["Country"]),
            "EventTime": datetime.now(
                timezone.utc
            ).isoformat()
        }

        producer.send(
            "retail-sales",
            value=event
        ).get(timeout=10)

        print(
            f"Gönderildi: {event['StockCode']} | "
            f"{event['Country']} | "
            f"{event['Quantity']} adet"
        )

        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nProducer durduruldu.")

finally:
    producer.close()