#Part A (Coding): 
# Clean this messy orders dataset (inconsistent casing, missing category) and compute: 
# (1) total revenue per category, (2) the top 2 best-selling products by quantity.
# ----------------------------------------------------------------------------------------------------------
#[ {"order_id": "O1", "product": "Wireless Mouse", "category": "electronics", "qty": 3,"unit_price": 20.0},
#  {"order_id": "O2", "product": "wireless mouse", "category": "Electronics", "qty": 2,"unit_price": 20.0},
# {"order_id": "O3", "product": "Yoga Mat", "category": "", "qty": 5, "unit_price": 15.0},
# {"order_id": "O4", "product": "Desk Lamp", "category": "Home", "qty": 1, "unit_price"25.0},
# {"order_id": "O5", "product": "Yoga Mat", "category": "Fitness", "qty": 2, "unit_price"15.0}]
#------------------------------------------------------------------------------------------------------------

import pandas as pd
import sqlite3

orders = [ 
 {"order_id": "O1", "product": "Wireless Mouse", "category": "electronics", "qty": 3,"unit_price": 20.0},
 {"order_id": "O2", "product": "wireless mouse", "category": "Electronics", "qty": 2,"unit_price": 20.0},
 {"order_id": "O3", "product": "Yoga Mat", "category": "", "qty": 5, "unit_price": 15.0},
 {"order_id": "O4", "product": "Desk Lamp", "category": "Home", "qty": 1, "unit_price": 25.0},
 {"order_id": "O5", "product": "Yoga Mat", "category": "Fitness", "qty": 2, "unit_price": 15.0}
]

df = pd.DataFrame(orders)
df['category'] = df['category'].str.strip().str.lower() 
df['product'] = df['product'].str.strip().str.lower()

fill_category = (
    df[df["category"] != ""].drop_duplicates("product")
    .set_index("product")["category"]
)
mask = df["category"] == ""
df.loc[mask, "category"] = df.loc[mask, "product"].map(fill_category)
print(df)

connection = sqlite3.connect(":memory:")
df.to_sql("orders", connection, index=False, if_exists="replace")

query1 = """
Select category, SUM(qty * unit_price) as ttl_revenue
From orders
Group by category
order by ttl_revenue desc;
"""

query2 = """
Select product, SUM(qty) as ttl_qty
From orders
Group by product
order by ttl_qty desc
Limit 2;
"""

revenue = pd.read_sql_query(query1, connection)
print("Revenue of the products by category: ",revenue)

top_products = pd.read_sql_query(query2, connection)
print("Top 2 best-selling products by quantity: ",top_products)
