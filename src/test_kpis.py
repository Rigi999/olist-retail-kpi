from load_data import load_orders, load_order_items
from transform import clean_orders, build_order_revenue, build_fact_orders
from kpis import kpi_orders_by_month, kpi_monthly_revenue, kpi_delivery

orders = clean_orders(load_orders())
items = load_order_items()
rev = build_order_revenue(items)
fact = build_fact_orders(orders, rev)

orders_by_month = kpi_orders_by_month(fact)
monthly_revenue = kpi_monthly_revenue(fact)

delivered = fact[fact["order_status"] == "delivered"]
delivery_kpis = kpi_delivery(delivered)

print("orders_by_month head:\n", orders_by_month.head())
print("\nmonthly_revenue head:\n", monthly_revenue.head())
print("\ndelivery_kpis:\n", delivery_kpis)
