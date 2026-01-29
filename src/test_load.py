from load_data import load_orders, load_order_items

orders = load_orders()
items = load_order_items()

print("orders shape:", orders.shape)
print("items shape:", items.shape)
print("orders columns:", list(orders.columns))
print("items columns:", list(items.columns))
