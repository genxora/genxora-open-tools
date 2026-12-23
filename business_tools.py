"""Offline retail calculations using decimal arithmetic."""
from decimal import Decimal

def money(value):
    n = Decimal(str(value))
    if not n.is_finite() or n < 0:
        raise ValueError("Expected a finite nonnegative number")
    return n

def profit(price, cost, fees=0):
    price, cost, fees = map(money, (price, cost, fees))
    net = price - cost - fees
    return {"profit": net, "margin_percent": net / price * 100 if price else None}

def convert_currency(amount, rate):
    return money(amount) * money(rate)

def inventory_value(rows):
    total = Decimal(0)
    for row in rows:
        stock = money(row["stock"])
        if stock != stock.to_integral_value():
            raise ValueError("Stock must be integral")
        total += money(row["cost"]) * stock
    return total
