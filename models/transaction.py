from dataclasses import dataclass, field
from typing import List, Dict
from datetime import datetime

@dataclass
class SaleItem:
    product_id: str
    name: str
    unit_price: float
    quantity: int
    def subtotal(self) -> float:
        return self.unit_price * self.quantity

@dataclass
class SaleTransaction:
    items: List[SaleItem]
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))
    @property
    def total(self) -> float:
        return sum(i.subtotal() for i in self.items)
    def to_dict(self) -> Dict:
        return {
            "timestamp": self.timestamp,
            "items": [{
                "product_id": i.product_id,
                "name": i.name,
                "unit_price": i.unit_price,
                "quantity": i.quantity
            } for i in self.items],
            "total": self.total,
        }
    @staticmethod
    def from_dict(d: Dict) -> "SaleTransaction":
        items = [SaleItem(**i) for i in d["items"]]
        return SaleTransaction(items=items, timestamp=d.get("timestamp"))