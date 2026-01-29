from load_data import load_orders, load_order_items
from transform import clean_orders, build_order_revenue, build_fact_orders

orders = clean_orders(load_orders())
order_items = load_order_items()

order_rev = build_order_revenue(order_items)
fact = build_fact_orders(orders, order_rev)

print("order_rev shape:", order_rev.shape)
print("fact shape:", fact.shape)
print("fact columns:", list(fact.columns))
print("fact revenue nulls:", fact["item_revenue"].isna().sum())
