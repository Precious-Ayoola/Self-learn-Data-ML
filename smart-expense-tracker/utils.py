from datetime import datetime


def get_month_key(date_str):
    """
    Convert 'YYY-MM-DD HH:MM:SS' to a month key like '2025-11'.
    """

    dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    return dt.strftime("%Y-%m")


def format_currency(amount):
    """Format a number as currency."""
    return f"{amount:,.2f}"


def calculate_total(expenses):
    """Calculate the total amount of expenses."""
    total = 0
    for e in expenses:
        total += e["amount"]
    return total
