import json, os
from typing import Any, Dict, List
from models.product import Product
from models.transaction import SaleTransaction

# data folder next to this file: MIST/data
DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
USERS_FILE = os.path.join(DATA_DIR, "users.json")
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
SALES_FILE = os.path.join(DATA_DIR, "sales.json")

def _ensure_files():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w", encoding="utf-8") as fp:
            json.dump({"users": []}, fp, indent=2)
    if not os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, "w", encoding="utf-8") as fp:
            json.dump({"products": []}, fp, indent=2)
    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", encoding="utf-8") as fp:
            json.dump({"sales": []}, fp, indent=2)

# ---- users ----
def load_users() -> List[Dict[str, Any]]:
    _ensure_files()
    with open(USERS_FILE, "r", encoding="utf-8") as fp:
        return json.load(fp).get("users", [])

def save_users(users: List[Dict[str, Any]]):
    _ensure_files()
    with open(USERS_FILE, "w", encoding="utf-8") as fp:
        json.dump({"users": users}, fp, indent=2)

# ---- products ----
def load_products() -> List[Product]:
    _ensure_files()
    with open(PRODUCTS_FILE, "r", encoding="utf-8") as fp:
        data = json.load(fp)
    return [Product.from_dict(p) for p in data.get("products", [])]

def save_products(products: List[Product]):
    _ensure_files()
    with open(PRODUCTS_FILE, "w", encoding="utf-8") as fp:
        json.dump({"products": [p.to_dict() for p in products]}, fp, indent=2)

# ---- sales ----
def load_sales() -> List[SaleTransaction]:
    _ensure_files()
    with open(SALES_FILE, "r", encoding="utf-8") as fp:
        data = json.load(fp)
    return [SaleTransaction.from_dict(s) for s in data.get("sales", [])]

def save_sales(sales: List[SaleTransaction]):
    _ensure_files()
    with open(SALES_FILE, "w", encoding="utf-8") as fp:
        json.dump({"sales": [s.to_dict() for s in sales]}, fp, indent=2)