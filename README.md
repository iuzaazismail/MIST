# MiniMart Inventory & Sales Tracker (MIST)

CLI app for a small store with **Admin**, **Manager**, and **Cashier** roles.
Data persists to JSON in `data/`. Reports export to `.txt`.

## Quick Start
```bash
# run from inside the MIST folder
python main.py
```
**Seed login:** `admin` / `admin123`

## Features
- **Admin:** user CRUD, user summary, export inventory & sales, top sellers/unsold
- **Manager:** product CRUD, restock, low‑stock alerts, stock status
- **Cashier:** view catalog, process purchase (updates stock & records sale), daily totals

## Data files
`data/users.json`, `data/products.json`, `data/sales.json`, reports in `data/`

## C integration (optional)
If `c/calculate_change.exe` exists, it’s used after a sale.
Otherwise the app prints a **Python fallback** line: `PY> Change due: ...`