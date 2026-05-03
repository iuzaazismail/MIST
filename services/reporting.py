import os
from collections import Counter
from typing import List, Tuple
from models.transaction import SaleTransaction
from services.data_store import load_products, load_sales

REPORTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))

def export_inventory_report(filename: str = "inventory_report.txt") -> str:
    products = load_products()
    path = os.path.join(REPORTS_DIR, filename)
    with open(path, "w", encoding="utf-8") as fp:
        fp.write("Inventory Report\n")
        fp.write("ID\tName\tPrice\tQty\n")
        for p in products:
            fp.write(f"{p.product_id}\t{p.name}\t{p.price:.2f}\t{p.quantity}\n")
    return path

def export_sales_report(filename: str = "sales_report.txt") -> str:
    sales: List[SaleTransaction] = load_sales()
    path = os.path.join(REPORTS_DIR, filename)
    with open(path, "w", encoding="utf-8") as fp:
        fp.write("Sales Report\n")
        for s in sales:
            fp.write(f"{s.timestamp} | items={len(s.items)} | total={s.total:.2f}\n")
    return path

def top_sellers() -> Tuple[List[tuple], List[str]]:
    """
    Returns:
      - top: list of (product_name, qty_sold) sorted desc
      - unsold: list of product names that never sold
    """
    sales = load_sales()
    counter = Counter()
    for s in sales:
        for i in s.items:
            counter[i.name] += i.quantity
    sold_names = set(counter.keys())
    all_products = load_products()
    unsold = [p.name for p in all_products if p.name not in sold_names]
    top = counter.most_common()
    return top, unsold