#!/usr/bin/env python3
"""A tiny shop dashboard over synthetic data. Standard library only.

    python3 app.py            writes shop.db and dashboard.html next to this file
"""
import datetime as dt
import random
import sqlite3
from pathlib import Path
from string import Template

HERE = Path(__file__).resolve().parent
TODAY = dt.date(2026, 12, 1)

QUERIES = {
    "revenue_30d": "SELECT ROUND(SUM(amount), 2) FROM orders WHERE order_date > date(:today, '-30 days')",
    "orders_30d": "SELECT COUNT(*) FROM orders WHERE order_date > date(:today, '-30 days')",
    "average_order_30d": "SELECT ROUND(AVG(amount), 2) FROM orders WHERE order_date > date(:today, '-30 days')",
    "active_customers": "SELECT COUNT(*) FROM customers WHERE unsubscribed = 0",
    "repeat_customers": """SELECT COUNT(*) FROM (SELECT customer_id FROM orders
                           GROUP BY customer_id HAVING COUNT(*) > 1)""",
}


def build_database(path: Path) -> sqlite3.Connection:
    """Synthetic customers and orders, the same on every run."""
    path.unlink(missing_ok=True)
    rng = random.Random(7)
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, unsubscribed INTEGER)")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, amount REAL)")
    db.executemany("INSERT INTO customers VALUES (?, ?)",
                   [(i, int(rng.random() < 0.08)) for i in range(1, 1188)])
    orders = []
    for i in range(1, 2401):
        day = TODAY - dt.timedelta(days=rng.randrange(180))
        orders.append((i, rng.randrange(1, 900), day.isoformat(), round(rng.uniform(8, 120), 2)))
    db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders)
    db.commit()
    return db


def values(db: sqlite3.Connection) -> dict:
    return {name: db.execute(sql, {"today": TODAY.isoformat()}).fetchone()[0] for name, sql in QUERIES.items()}


def render(numbers: dict) -> str:
    shown = {name: f"{value:,.2f}" if isinstance(value, float) else f"{value:,}" for name, value in numbers.items()}
    template = Template((HERE / "template.html").read_text())
    return template.substitute(shown, today=TODAY.isoformat())


def main() -> None:
    db = build_database(HERE / "shop.db")
    (HERE / "dashboard.html").write_text(render(values(db)))
    db.close()


if __name__ == "__main__":
    main()
