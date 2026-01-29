import pandas as pd


def kpi_orders_by_month(fact: pd.DataFrame) -> pd.DataFrame:
    """
    Orders count by purchase_month.
    Returns columns: [purchase_month, orders_count]
    """
    out = (
        fact.groupby("purchase_month")["order_id"]
        .nunique()
        .sort_index()
        .reset_index()
    )
    out.columns = ["purchase_month", "orders_count"]
    return out


def kpi_monthly_revenue(fact: pd.DataFrame) -> pd.DataFrame:
    """
    Monthly revenue by purchase_month.
    Returns columns: [purchase_month, item_revenue]
    """
    out = (
        fact.groupby("purchase_month")["item_revenue"]
        .sum()
        .sort_index()
        .reset_index()
    )
    return out


def kpi_delivery(delivered_fact: pd.DataFrame) -> pd.DataFrame:
    """
    Delivery KPIs on delivered orders only.
    Outputs a one-row DataFrame with:
      - avg_delivery_days
      - on_time_rate
    """
    df = delivered_fact.copy()

    df["delivery_days"] = (df["order_delivered_customer_date"] - df["order_purchase_timestamp"]).dt.days
    avg_delivery_days = df["delivery_days"].mean()

    df["on_time"] = df["order_delivered_customer_date"] <= df["order_estimated_delivery_date"]
    on_time_rate = df["on_time"].mean()

    return pd.DataFrame(
        {"avg_delivery_days": [avg_delivery_days], "on_time_rate": [on_time_rate]}
    )
