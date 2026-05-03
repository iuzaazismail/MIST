import hashlib
from typing import Optional, Tuple, Dict, Any, List
from models.user import AdminUser, ManagerUser, CashierUser, User
from services.data_store import load_users, save_users

SALT = "mist$2025"  # simple demo salt

def hash_password(pw: str) -> str:
    return hashlib.sha256((SALT + pw).encode("utf-8")).hexdigest()

def user_factory(d: Dict[str, Any]) -> User:
    role = d["role"]
    if role == "admin":
        return AdminUser(d["username"], d["password_hash"], "admin")
    if role == "manager":
        return ManagerUser(d["username"], d["password_hash"], "manager")
    if role == "cashier":
        return CashierUser(d["username"], d["password_hash"], "cashier")
    raise ValueError("Unknown role")

def authenticate(username: str, password: str) -> Optional[User]:
    for u in load_users():
        if u["username"].lower() == username.lower():
            if u["password_hash"] == hash_password(password):
                return user_factory(u)
    return None

def user_exists(username: str) -> bool:
    return any(u["username"].lower() == username.lower() for u in load_users())

def create_user(username: str, password: str, role: str) -> Tuple[bool, str]:
    if role not in {"admin", "manager", "cashier"}:
        return False, "Invalid role."
    if user_exists(username):
        return False, "Username already exists."
    users = load_users()
    users.append({"username": username, "password_hash": hash_password(password), "role": role})
    save_users(users)
    return True, f"User '{username}' created."

def edit_user(username: str, new_password: Optional[str] = None, new_role: Optional[str] = None) -> Tuple[bool, str]:
    users = load_users()
    for u in users:
        if u["username"].lower() == username.lower():
            if new_password:
                u["password_hash"] = hash_password(new_password)
            if new_role:
                if new_role not in {"admin", "manager", "cashier"}:
                    return False, "Invalid new role."
                u["role"] = new_role
            save_users(users)
            return True, "User updated."
    return False, "User not found."

def delete_user(username: str) -> Tuple[bool, str]:
    users = load_users()
    for i, u in enumerate(users):
        if u["username"].lower() == username.lower():
            del users[i]
            save_users(users)
            return True, "User deleted."
    return False, "User not found."

def list_users_by_role() -> Dict[str, List[str]]:
    roles = {"admin": [], "manager": [], "cashier": []}
    for u in load_users():
        roles.setdefault(u["role"], []).append(u["username"])
    return roles