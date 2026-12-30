
"""Part D: forecast how much of each item the canteen will sell, and turn it into a cooking plan.

Write `forecast` and `cooking_plan` so they do exactly what their docstrings say.
"""

from __future__ import annotations

from collections import defaultdict
from datetime import timedelta


def forecast(orders: list[dict], days: int = 7) -> dict[str, dict[str, int]]:
    """Predict item sales using the average sales for the same weekday."""

    if not orders or days <= 0:
        return {}

    # Find the first and last order dates.
    order_dates = [order["ts"].date() for order in orders]
    first_date = min(order_dates)
    last_date = max(order_dates)

    # Collect all items.
    items = sorted({order["item"] for order in orders})

    # Store quantity sold for each item on each date.
    sales = defaultdict(lambda: defaultdict(int))

    for order in orders:
        date = order["ts"].date()
        sales[date][order["item"]] += order["qty"]

    # Include dates with no orders as zero-sales days.
    daily_sales = {}
    current_date = first_date

    while current_date <= last_date:
        daily_sales[current_date] = {
            item: sales[current_date][item] for item in items
        }
        current_date += timedelta(days=1)

    # Calculate average sales for each weekday and item.
    weekday_averages = defaultdict(dict)

    for weekday in range(7):
        matching_dates = [
            date for date in daily_sales if date.weekday() == weekday
        ]

        for item in items:
            if matching_dates:
                average = sum(
                    daily_sales[date][item] for date in matching_dates
                ) / len(matching_dates)
            else:
                average = 0

            weekday_averages[weekday][item] = average

    # Predict sales for the days after the last order date.
    result = {}

    for offset in range(1, days + 1):
        future_date = last_date + timedelta(days=offset)
        weekday = future_date.weekday()

        result[future_date.strftime("%Y-%m-%d")] = {
            item: max(0, int(round(weekday_averages[weekday][item])))
            for item in items
        }

    return result


def cooking_plan(fc: dict[str, dict[str, int]]) -> list[str]:
    """Create an alphabetical cooking plan with total quantities and busiest days."""

    if not fc:
        return []

    items = sorted({
        item
        for daily_forecast in fc.values()
        for item in daily_forecast
    })

    plan = []

    for item in items:
        total = sum(
            daily_forecast.get(item, 0)
            for daily_forecast in fc.values()
        )

        # Find the date with the highest predicted quantity.
        busiest_date = max(
            fc,
            key=lambda date: fc[date].get(item, 0)
        )

        busiest_quantity = fc[busiest_date].get(item, 0)

        plan.append(
            f"{item}: cook {total} over the next {len(fc)} days, "
            f"most on {__import__('datetime').datetime.strptime(busiest_date, '%Y-%m-%d').strftime('%a %Y-%m-%d')} "
            f"({busiest_quantity})"
        )

    return plan


def mae(fc: dict[str, dict[str, int]], actual: dict[str, dict[str, int]]) -> float:
    """Mean absolute error: the average of |forecast - actual| over every (date, item) in actual."""
    errors = [
        abs(fc.get(date, {}).get(item, 0) - quantity)
        for date in actual
        for item, quantity in actual[date].items()
    ]
    return sum(errors) / len(errors) if errors else 0.0
