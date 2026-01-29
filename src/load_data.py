import pandas as pd
from pathlib import Path


DATA_RAW = Path(__file__).resolve().parents[1] / "data" / "raw"


def load_orders():
    path = DATA_RAW / "olist_orders_dataset.csv"
    return pd.read_csv(path)


def load_order_items():
    path = DATA_RAW / "olist_order_items_dataset.csv"
    return pd.read_csv(path)
