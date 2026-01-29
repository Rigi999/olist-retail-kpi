import pandas as pd


ORDER_DATE_COLS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]


def clean_orders(orders: pd.DataFrame) -> pd.DataFrame:
    """
    Convert order timestamp columns to datetime and add purchase_month.
    Returns a copy (does not mutate the input).
    """
    df = orders.copy()

    # Convert all order date columns to datetime safely
    for col in ORDER_DATE_COLS:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # Create a monthly feature for KPI grouping (YYYY-MM)
    df["purchase_month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)

    return df


def build_order_revenue(order_items: pd.DataFrame) -> pd.DataFrame:
    """
    Build order-level revenue from order_items.
    Revenue logic:
      item_revenue = price + freight_value
      order_revenue = sum(item_revenue) grouped by order_id
    Returns: DataFrame with columns [order_id, item_revenue]
    """
    df = order_items.copy()

    df["item_revenue"] = df["price"] + df["freight_value"]

    order_rev = (
        df.groupby("order_id")["item_revenue"]
        .sum()
        .reset_index()
    )

    return order_rev


def build_fact_orders(orders: pd.DataFrame, order_revenue: pd.DataFrame) -> pd.DataFrame:
    """
    Join cleaned orders with order revenue (left join) and select fact columns.
    Each row = one order.
    """
    merged = orders.merge(order_revenue, on="order_id", how="left")
    merged["item_revenue"] = merged["item_revenue"].fillna(0)

    fact_cols = [
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
        "purchase_month",
        "item_revenue",
    ]

    return merged[fact_cols].copy()
