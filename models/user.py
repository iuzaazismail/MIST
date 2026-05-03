from abc import ABC, abstractmethod

class User(ABC):
    """
    Base user with encapsulation (private attributes) to satisfy OOP rubric.
    """
    def __init__(self, username: str, password_hash: str, role: str):
        self.__username = username
        self.__password_hash = password_hash
        self.__role = role

    @property
    def username(self) -> str:
        return self.__username

    @property
    def role(self) -> str:
        return self.__role

    def check_password(self, password_hash: str) -> bool:
        return self.__password_hash == password_hash

    @abstractmethod
    def get_dashboard(self):
        """Return role-specific menu items [(label, action_key), ...]."""
        pass

class AdminUser(User):
    def get_dashboard(self):
        return [
            ("Create user", "create_user"),
            ("Edit user", "edit_user"),
            ("Delete user", "delete_user"),
            ("View user summary", "view_user_summary"),
            ("Export inventory report", "export_inventory_report"),
            ("Export sales report", "export_sales_report"),
            ("View top sellers", "view_top_sellers"),
            ("Logout", "logout"),
        ]

class ManagerUser(User):
    def get_dashboard(self):
        return [
            ("Add product", "add_product"),
            ("Edit product", "edit_product"),
            ("Delete product", "delete_product"),
            ("Restock inventory", "restock_product"),
            ("View low-stock alerts", "view_low_stock"),
            ("Generate stock status", "generate_stock_status"),
            ("Logout", "logout"),
        ]

class CashierUser(User):
    def get_dashboard(self):
        return [
            ("View product catalog", "view_catalog"),
            ("Process customer purchase", "process_purchase"),
            ("View daily transactions", "view_daily_transactions"),
            ("Logout", "logout"),
        ]