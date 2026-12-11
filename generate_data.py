import os
import pandas as pd

os.makedirs("data", exist_ok=True)

raw_data = [
    {"Order ID": "ORD-1001", "Order Date": "2026-11-01", "Customer Name": "  aarav sharma ", "City": "hyderabad", "Category": "Electronics", "Quantity": 2, "Unit Price": "15000.50"},
    {"Order ID": "ORD-1002", "Order Date": "02/11/2026", "Customer Name": "PRIYA NAIR", "City": "Bengaluru", "Category": "Furniture", "Quantity": 1, "Unit Price": "8500.00"},
    {"Order ID": "ORD-1002", "Order Date": "02/11/2026", "Customer Name": "PRIYA NAIR", "City": "Bengaluru", "Category": "Furniture", "Quantity": 1, "Unit Price": "8500.00"},
    {"Order ID": "ORD-1003", "Order Date": "2026-11-03", "Customer Name": "rohan verma", "City": None, "Category": "Office Supplies", "Quantity": 5, "Unit Price": None},
    {"Order ID": "ORD-1004", "Order Date": "2026-11-04", "Customer Name": "Sneha Reddy", "City": "  chennai  ", "Category": "Electronics", "Quantity": -2, "Unit Price": "12000.00"},
    {"Order ID": "ORD-1005", "Order Date": "2026-11-05", "Customer Name": "Vikram Rao", "City": "Vijayawada", "Category": "Furniture", "Quantity": 3, "Unit Price": "4200.75"},
    {"Order ID": None, "Order Date": "2026-11-06", "Customer Name": "Unknown", "City": "Pune", "Category": "Electronics", "Quantity": 1, "Unit Price": "999.00"},
]

df = pd.DataFrame(raw_data)
df.to_csv("data/raw_sales.csv", index=False)
print("Created data/raw_sales.csv with", len(df), "rows.")