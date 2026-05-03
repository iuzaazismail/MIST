# MIST — Manual Test Cases

**Environment:** Windows, Python 3.13, run from `MIST/` with `python main.py`  
**Data location:** `data/users.json`, `data/products.json`, `data/sales.json`  
**Note:** If numbers differ because you’ve already tested, focus on the described effect (e.g., “quantity decreases by purchase amount”).  
To reset seed products/sales for a clean run: set
- `data/products.json` → `{ "products": [] }`
- `data/sales.json` → `{ "sales": [] }`
then start the app again.

| # | Scenario | Steps / Inputs | Expected | Actual |
|---|----------|----------------|----------|--------|
| 1 | Admin login (seed) | Start app → Username `admin` / Password `admin123` | Login succeeds; Admin menu shown |  |
| 2 | Wrong password rejected | Try `admin` / `wrongpass` | “Invalid credentials.” and remain at login |  |
| 3 | Create manager user | Admin → **Create user** → `manager1 / manager123 / manager` | Message “User 'manager1' created.”; appears under Manager role |  |
| 4 | Create cashier user | Admin → **Create user** → `cashier1 / cash123 / cashier` | Message “User 'cashier1' created.”; appears under Cashier role |  |
| 5 | Duplicate username blocked | Admin → **Create user** with username `manager1` again | “Username already exists.” |  |
| 6 | View user summary | Admin → **View user summary** | Lists users under `admin / manager / cashier` correctly |  |
| 7 | Add product | Login as `manager1` → **Add product** → `P200, Sugar 1kg, 25.00, 30` | “Product added.”; shows in stock status |  |
| 8 | Edit product price | Manager → **Edit product** `P200`, new price `27.50` | “Product updated.”; stock status shows 27.50 |  |
| 9 | Restock product | Manager → **Restock inventory** `P102`, add `10` | “Product restocked.”; quantity for `P102` increased by 10 |  |
|10 | Low-stock alert works | Ensure one item has qty ≤ 5 (e.g., `P102` before restock) → **View low-stock alerts** | Item appears when qty ≤ threshold; disappears after restock |  |
|11 | Cashier purchase flow | Login `cashier1` → **Process customer purchase**: `P100 x2`, `P101 x1` → checkout → `Amount paid: 100` | Receipt printed; `PY> Change due: …`; product quantities decrease by `2` and `1`; sale recorded |  |
|12 | Insufficient stock blocked | Cashier → buy more than available qty for any item | Message “Insufficient stock. Available: …”; no item added |  |
|13 | Daily totals | Cashier → **View daily transactions** | Shows count ≥ 1 and revenue equals sum of today’s sales |  |
|14 | Export inventory report | Admin → **Export inventory report** | File `data/inventory_report.txt` created with current items |  |
|15 | Export sales report | Admin → **Export sales report** | File `data/sales_report.txt` created listing each sale |  |
|16 | Top sellers / Unsold | Admin → **View top sellers** (after at least one sale) | List shows items sold with quantities; “Unsold” lists never-sold products |  |
|17 | Persistence across restart | Close app → reopen → **View catalog** / **stock status** | Previously saved quantities/users/sales still present |  |
|18 | Delete user | Admin → **Delete user** `manager1` (or a test user) | “User deleted.”; user absent from summary; cannot log in as that user |  |

## Notes
- For demo clarity, the change line starts with **`PY>`** when the Python fallback runs (C exe optional).
- Evidence to capture in your report: screenshots of the CLI menus, the two exported `.txt` reports, and the JSON files before/after a purchase.