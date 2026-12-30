
"""Part A: clean the canteen's orders and answer the manager's questions.

Write each function so it does exactly what its docstring says.
"""

from __future__ import annotations

import csv
from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict

PAYMENTS = ("cash", "upi", "card")


def load_menu(path: str | Path) -> dict[str, dict]:
    """The menu as {item: {"category": str, "price": float}}. Done for you."""
    with open(path, newline="", encoding="utf-8") as f:
        return {
            r["item"]: {
                "category": r["category"],
                "price": float(r["price"])
            }
            for r in csv.DictReader(f)
        }


def load_orders(path: str | Path) -> list[dict]:
    """Read every raw CSV row as a dictionary of strings."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def clean(rows: list[dict], menu: dict[str, dict]) -> list[dict]:
    """Validate and clean the raw orders."""

    cleaned_orders = []
    seen_ids = set()

    # Create a lookup for menu names, ignoring case and extra spaces.
    menu_lookup = {
        " ".join(item.split()).casefold(): item
        for item in menu
    }

    for row in rows:
        try:
            order_id = row["order_id"].strip()

            # Skip duplicate or empty order IDs.
            if not order_id or order_id in seen_ids:
                continue

            seen_ids.add(order_id)

            # Parse both supported date formats.
            timestamp = row["timestamp"].strip()

            try:
                ts = datetime.strptime(timestamp, "%Y-%m-%d %H:%M")
            except ValueError:
                ts = datetime.strptime(timestamp, "%d/%m/%Y %H:%M")

            # Validate quantity.
            qty = int(row["qty"])
            if qty <= 0:
                continue

            # Clean item name and match with menu.
            raw_item = " ".join(row["item"].split())
            item = menu_lookup.get(raw_item.casefold())

            if item is None:
                continue

            # Validate payment method.
            payment = row["payment"].strip().lower()

            if payment not in PAYMENTS:
                continue

            cleaned_orders.append({
                "order_id": order_id,
                "ts": ts,
                "student_id": row["student_id"].strip(),
                "item": item,
                "qty": qty,
                "payment": payment,
                "price": float(menu[item]["price"])
            })

        except (KeyError, ValueError, TypeError, AttributeError):
            # Skip broken or invalid rows.
            continue

    return cleaned_orders


def total_revenue(orders: list[dict]) -> float:
    """Calculate total revenue rounded to 2 decimal places."""

    revenue = sum(
        order["qty"] * order["price"]
        for order in orders
    )

    return round(revenue, 2)


def top_items(orders: list[dict], n: int = 3) -> list[tuple[str, int]]:
    """Return the n best-selling items, with alphabetical tie-breaking."""

    quantities = Counter()

    for order in orders:
        quantities[order["item"]] += order["qty"]

    return sorted(
        quantities.items(),
        key=lambda x: (-x[1], x[0])
    )[:max(0, n)]


def busiest_hour(orders: list[dict]) -> int:
    """Return the hour with the most orders."""

    if not orders:
        return 0

    hour_counts = Counter(
        order["ts"].hour
        for order in orders
    )

    # Highest count first; earlier hour wins ties.
    return min(
        hour_counts,
        key=lambda hour: (-hour_counts[hour], hour)
    )


def revenue_by_day(orders: list[dict]) -> dict[str, float]:
    """Calculate daily revenue in chronological order."""

    daily_revenue = defaultdict(float)

    for order in orders:
        date = order["ts"].strftime("%Y-%m-%d")
        daily_revenue[date] += order["qty"] * order["price"]

    return {
        date: round(daily_revenue[date], 2)
        for date in sorted(daily_revenue)
    }

