from models.user import AdminUser, ManagerUser, CashierUser, User
from models.transaction import SaleTransaction, SaleItem
from utils.validators import read_int, read_nonempty, read_float
from services.auth import (
    authenticate, create_user, edit_user, delete_user, list_users_by_role, hash_password
)
from services.data_store import load_users, save_users, load_sales, save_sales, load_products, save_products
from services import inventory_manager as inv
import os, subprocess
from datetime import date
from services import inventory_manager as inv
from services import reporting as rep

BANNER = "MiniMart Inventory & Sales Tracker (MIST) - CLI"

def ensure_seed_admin_and_products():
    # seed admin
    users = load_users()
    if not any(u["role"] == "admin" for u in users):
        users.append({"username": "admin", "password_hash": hash_password("admin123"), "role": "admin"})
        save_users(users)
    # seed some demo products if empty
    if not inv.list_products():
        inv.add_product("P100", "Milk 1L", 18.5, 12)
        inv.add_product("P101", "Bread Loaf", 15.0, 20)
        inv.add_product("P102", "Eggs (6)", 25.0, 4)  # low stock example

def login_loop():
    print(f"\n=== {BANNER} ===\n")
    while True:
        u = input("Username: ").strip()
        p = input("Password: ").strip()
        user = authenticate(u, p)
        if user:
            menu_loop(user)
        else:
            print("Invalid credentials.")
        again = input("Login again? (y/n): ").strip().lower()
        if again != "y":
            break

def menu_loop(user: User):
    while True:
        print(f"\n=== {BANNER} ===")
        print(f"Logged in as: {user.username} ({user.role})")
        actions = user.get_dashboard()
        for i, (label, _) in enumerate(actions, start=1):
            print(f"{i}. {label}")
        choice = read_int("Choose an option: ", 1, len(actions))
        label, action = actions[choice - 1]
        if action == "logout":
            print("Logging out..."); break
        handle_action(user, action)

def handle_action(user: User, action: str):
    if isinstance(user, AdminUser):
        handle_admin(action)
    elif isinstance(user, ManagerUser):
        handle_manager(action)
    elif isinstance(user, CashierUser):
        handle_cashier(action)

# ---- Admin actions ----
def handle_admin(action: str):
    if action == "create_user":
        username = read_nonempty("New username: ")
        password = read_nonempty("Temp password: ")
        role = read_nonempty("Role (admin/manager/cashier): ").lower()
        ok, msg = create_user(username, password, role)
        print(msg)
    elif action == "edit_user":
        username = read_nonempty("Username to edit: ")
        new_pw = input("New password (blank to skip): ").strip()
        new_role = input("New role (admin/manager/cashier, blank to skip): ").strip().lower() or None
        ok, msg = edit_user(username, new_password=new_pw or None, new_role=new_role)
        print(msg)
    elif action == "delete_user":
        username = read_nonempty("Username to delete: ")
        ok, msg = delete_user(username)
        print(msg)
    elif action == "view_user_summary":
        roles = list_users_by_role()
        print("\nUser summary by role:")
        for role, names in roles.items():
            print(f"- {role}: {', '.join(names) if names else '(none)'}")
    elif action == "export_inventory_report":
        path = rep.export_inventory_report()
        print(f"Inventory report exported to: {path}")
    elif action == "export_sales_report":
        path = rep.export_sales_report()
        print(f"Sales report exported to: {path}")
    elif action == "view_top_sellers":
        top, unsold = rep.top_sellers()
        print("\nTop sellers:")
        for name, qty in top:
            print(f"{name}: {qty}")
        print("\nUnsold:")
        print(", ".join(unsold) if unsold else "All products sold at least once.")
    else:
        print("[Unknown action]")

# ---- Manager actions ----
def handle_manager(action: str):
    if action == "add_product":
        pid = read_nonempty("Product ID: ")
        name = read_nonempty("Name: ")
        price = read_float("Price: ", 0)
        qty = read_int("Quantity: ", 0)
        print(inv.add_product(pid, name, price, qty))
    elif action == "edit_product":
        pid = read_nonempty("Product ID to edit: ")
        name = input("New name (blank to skip): ").strip() or None
        price_str = input("New price (blank to skip): ").strip()
        price = float(price_str) if price_str else None
        print(inv.edit_product(pid, name=name, price=price))
    elif action == "delete_product":
        pid = read_nonempty("Product ID to delete: ")
        print(inv.delete_product(pid))
    elif action == "restock_product":
        pid = read_nonempty("Product ID: ")
        amount = read_int("Add quantity: ", 1)
        print(inv.restock_product(pid, amount))
    elif action == "view_low_stock":
        low = inv.view_low_stock()
        if not low:
            print("No low-stock items.")
        else:
            print("Low-stock:")
            for p in low:
                print(f"{p.product_id} | {p.name} | qty={p.quantity}")
    elif action == "generate_stock_status":
        status = inv.stock_status()
        print("Current stock status:")
        for p in status:
            print(f"{p['product_id']} | {p['name']} | price={p['price']:.2f} | qty={p['quantity']}")
    else:
        print("[Unknown action]")

# ---- Cashier actions ----
def _maybe_run_change_calculator(total: float, paid: float):
    exe = "calculate_change.exe" if os.name == "nt" else "calculate_change"
    exe_path = os.path.join(os.path.dirname(__file__), "c", exe)
    if os.path.exists(exe_path):
        try:
            out = subprocess.run([exe_path, f"{total:.2f}", f"{paid:.2f}"],
                                 capture_output=True, text=True, check=True)
            print(out.stdout.strip())  # would show "C> ..." if compiled
            return
        except Exception as e:
            print(f"[Note] C utility failed, using Python: {e}")

    # ---- Python fallback (clearly labeled) ----
    change = paid - total
    if change < 0:
        print(f"PY> Amount insufficient by {-change:.2f}")
    else:
        print(f"PY> Change due: {change:.2f}")

def handle_cashier(action: str):
    if action == "view_catalog":
        for p in inv.list_products():
            print(f"{p.product_id} | {p.name} | {p.price:.2f} | qty={p.quantity}")
    elif action == "process_purchase":
        products = inv.list_products()
        prod_map = {p.product_id: p for p in products}
        basket: list[SaleItem] = []
        while True:
            pid = input("Product ID (blank to checkout): ").strip()
            if not pid:
                break
            if pid not in prod_map:
                print("Invalid product ID."); continue
            qty = read_int("Quantity: ", 1)
            p = prod_map[pid]
            if qty > p.quantity:
                print(f"Insufficient stock. Available: {p.quantity}"); continue
            basket.append(SaleItem(product_id=p.product_id, name=p.name, unit_price=p.price, quantity=qty))
        if not basket:
            print("No items added."); return
        # Update stock
        for item in basket:
            prod_map[item.product_id].quantity -= item.quantity
        save_products(list(prod_map.values()))
        # Record sale
        t = SaleTransaction(items=basket)
        sales = load_sales()
        sales.append(t)
        save_sales(sales)
        # Payment & receipt
        print(f"Total: {t.total:.2f}")
        paid = read_float("Amount paid: ", 0)
        _maybe_run_change_calculator(t.total, paid)
        print("Receipt:")
        print("------------------------------")
        for i in basket:
            print(f"{i.name} x{i.quantity} @ {i.unit_price:.2f} = {i.subtotal():.2f}")
        print(f"TOTAL: {t.total:.2f}")
    elif action == "view_daily_transactions":
        today = date.today().isoformat()
        count = 0
        revenue = 0.0
        for s in load_sales():
            if s.timestamp.startswith(today):
                count += 1
                revenue += s.total
        print(f"Transactions today: {count}, revenue: {revenue:.2f}")
    else:
        print("[Unknown action]")

if __name__ == "__main__":
    ensure_seed_admin_and_products()
    login_loop()