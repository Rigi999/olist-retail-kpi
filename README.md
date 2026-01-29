\# Olist Retail / E-commerce Data Pipeline (Pandas)



A portfolio-style data project using the Olist Brazilian E-commerce dataset.

Goal: build a clean, reproducible pipeline that loads raw CSVs, performs basic cleaning and joins, creates KPIs, and exports analytics-ready outputs (CSV + Parquet).



\## Tech

\- Python (Pandas)

\- Output formats: CSV, Parquet (pyarrow)

\- OS: Windows



\## Dataset

Source tables used (raw):

\- olist\_orders\_dataset.csv

\- olist\_order\_items\_dataset.csv

\- olist\_customers\_dataset.csv

\- olist\_order\_payments\_dataset.csv (not used yet in v1)

\- olist\_products\_dataset.csv (not used yet in v1)

\- olist\_sellers\_dataset.csv (not used yet in v1)

\- olist\_order\_reviews\_dataset.csv (not used yet in v1)

\- product\_category\_name\_translation.csv (not used yet in v1)

\- olist\_geolocation\_dataset.csv (not used yet in v1)



\## Data modeling (v1)

\### Fact table (order-level)

`data/processed/fact\_orders.(csv|parquet)`  

Each row = one order (99,441 rows, 10 columns). Includes:

\- Identifiers: order\_id, customer\_id

\- Status: order\_status

\- Timestamps converted to datetime

\- Feature: purchase\_month

\- Revenue (order-level): item\_revenue



Revenue logic:

\- Item revenue = price + freight\_value (from order\_items)

\- Order revenue = sum(item\_revenue) grouped by order\_id

\- Joined to orders with a left join (orders without items -> revenue = 0)



\## KPIs (v1)

\- Orders by month: `data/processed/orders\_by\_month.csv`

\- Monthly revenue:

&nbsp; - `data/processed/monthly\_revenue.csv`

&nbsp; - `data/processed/monthly\_revenue.parquet`



\## Project structure







\## How to run

1\) Download dataset into `data/raw` (Kaggle)

2\) Open the notebook:

\- `notebooks/01\_explore\_raw\_data.ipynb`



\## Next steps (planned)

\- Payments aggregation (multi-row per order)

\- Product categories (English translation) + category KPIs

\- Seller KPIs

\- Delivery performance KPIs (delivery\_days)

\- Convert notebook workflow into Python scripts under `src/`



