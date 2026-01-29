from pathlib import Path
import pandas as pd

from load_data import load_orders, load_order_items
from transform import clean_orders, build_order_revenue, build_fact_orders
from kpis import kpi_orders_by_month, kpi_monthly_revenue, kpi_delivery


DATA_PROCESSED = Path(__file__).resolve().parents[1] / "data" / "processed"


def main():
    # 1) Load raw data
    orders_raw = load_orders()
    items_raw = load_order_items()

    # 2) Transform
    orders = clean_orders(orders_raw)
    order_rev = build_order_revenue(items_raw)
    fact = build_fact_orders(orders, order_rev)

    # 3) Save fact table
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    fact.to_csv(DATA_PROCESSED / "fact_orders.csv", index=False)
    fact.to_parquet(DATA_PROCESSED / "fact_orders.parquet", index=False)

    # 4) KPIs
    orders_by_month = kpi_orders_by_month(fact)
    monthly_revenue = kpi_monthly_revenue(fact)

    delivered = fact[fact["order_status"] == "delivered"]
    delivery_kpis = kpi_delivery(delivered)

    # 5) Save KPIs
    orders_by_month.to_csv(DATA_PROCESSED / "orders_by_month.csv", index=False)

    monthly_revenue.to_csv(DATA_PROCESSED / "monthly_revenue.csv", index=False)
    monthly_revenue.to_parquet(DATA_PROCESSED / "monthly_revenue.parquet", index=False)

    delivery_kpis.to_csv(DATA_PROCESSED / "delivery_kpis.csv", index=False)
    delivery_kpis.to_parquet(DATA_PROCESSED / "delivery_kpis.parquet", index=False)

    print("✅ Pipeline finished. Outputs saved to data/processed/")


if __name__ == "__main__":
    main()
