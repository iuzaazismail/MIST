from typing import List, Optional, Dict
from models.product import Product
from services.data_store import load_products, save_products

LOW_STOCK_THRESHOLD = 5

def _find(products: List[Product], product_id: str) -> Optional[Product]:
    for p in products:
        if p.product_id == product_id:
            return p
    return None

def add_product(product_id: str, name: str, price: float, quantity: int) -> str:
    products = load_products()
    if any(p.product_id == product_id for p in products):
        return "Product ID already exists."
    products.append(Product(product_id=product_id, name=name, price=price, quantity=quantity))
    save_products(products)
    return "Product added."

def edit_product(product_id: str, name: Optional[str] = None, price: Optional[float] = None) -> str:
    products = load_products()
    p = _find(products, product_id)
    if not p:
        return "Product not found."
    if name:
        p.name = name
    if price is not None:
        p.price = price
    save_products(products)
    return "Product updated."

def delete_product(product_id: str) -> str:
    products = load_products()
    idx = next((i for i, p in enumerate(products) if p.product_id == product_id), None)
    if idx is None:
        return "Product not found."
    products.pop(idx)
    save_products(products)
    return "Product deleted."

def restock_product(product_id: str, amount: int) -> str:
    products = load_products()
    p = _find(products, product_id)
    if not p:
        return "Product not found."
    p.quantity += amount
    save_products(products)
    return "Product restocked."

def view_low_stock() -> List[Product]:
    return [p for p in load_products() if p.quantity <= LOW_STOCK_THRESHOLD]

def list_products() -> List[Product]:
    return load_products()

def stock_status() -> List[Dict]:
    return [p.to_dict() for p in load_products()]