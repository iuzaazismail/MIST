from dataclasses import dataclass
from typing import Dict

@dataclass
class Product:
    product_id: str
    name: str
    price: float
    quantity: int = 0

    def to_dict(self) -> Dict:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": float(self.price),
            "quantity": int(self.quantity),
        }

    @staticmethod
    def from_dict(d: Dict) -> "Product":
        return Product(
            product_id=d["product_id"],
            name=d["name"],
            price=float(d["price"]),
            quantity=int(d["quantity"]),
        )