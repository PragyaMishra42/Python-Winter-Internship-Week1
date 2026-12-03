"""
Personal Expense Tracker - Week 4 Mini Project (Python Winter Internship).
Intern: Pragya Kumari

Menu-driven CLI application that records expenses (Date, Category, Amount),
persists records in a CSV file using Python's csv module, loads saved records
automatically on startup, and computes category-wise and monthly summaries.
"""

import calendar
import csv
import math
from datetime import datetime
from pathlib import Path

DEFAULT_CSV_PATH = (
    Path(__file__).with_name("expenses.csv")
    if "__file__" in globals()
    else Path("expenses.csv")
)
CSV_FIELDNAMES = ["date", "category", "amount"]


def validate_date(date_str: str) -> str:
    """Validate YYYY-MM-DD format and return the normalized date string."""
    cleaned = date_str.strip()
    if not cleaned:
        raise ValueError("Date cannot be empty. Use YYYY-MM-DD format.")
    try:
        parsed = datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(
            f"Invalid date '{cleaned}'. Please use YYYY-MM-DD (e.g., 2026-11-15)."
        ) from exc
    return parsed.strftime("%Y-%m-%d")


def validate_category(category: str) -> str:
    """Validate that category is non-empty and normalize capitalization."""
    cleaned = " ".join(category.strip().split())
    if not cleaned:
        raise ValueError("Category cannot be empty.")
    return cleaned.title()


def validate_amount(amount_input: str | int | float) -> float:
    """Validate that amount is a finite positive number (> 0)."""
    try:
        amount = float(str(amount_input).strip())
    except ValueError as exc:
        raise ValueError(f"Invalid amount '{amount_input}'. Enter a numeric value.") from exc
    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return round(amount, 2)


def load_expenses(csv_path: str | Path = DEFAULT_CSV_PATH) -> tuple[list[dict], str]:
    """Load expenses from CSV if present; handle a missing file gracefully."""
    path = Path(csv_path)
    if not path.exists():
        return [], f"Notice: '{path.name}' not found. Starting with an empty expense list."

    expenses: list[dict] = []
    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if not row:
                continue
            date_val = validate_date(row["date"])
            cat_val = validate_category(row["category"])
            amt_val = validate_amount(row["amount"])
            expenses.append({"date": date_val, "category": cat_val, "amount": amt_val})

    return expenses, f"Loaded {len(expenses)} expense(s) from '{path.name}'."


def save_expenses(expenses: list[dict], csv_path: str | Path = DEFAULT_CSV_PATH) -> str:
    """Write all expenses to the CSV file using Python's csv module."""
    path = Path(csv_path)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDNAMES)
        writer.writeheader()
        for item in expenses:
            writer.writerow(
                {
                    "date": item["date"],
                    "category": item["category"],
                    "amount": f"{item['amount']:.2f}",
                }
            )
    return f"Saved {len(expenses)} expense(s) to '{path.name}'."


def add_expense(
    expenses: list[dict],
    date_str: str,
    category: str,
    amount_input: str | int | float,
    csv_path: str | Path = DEFAULT_CSV_PATH,
) -> tuple[bool, str]:
    """Validate inputs, append a new expense, and persist all records to CSV."""
    try:
        valid_date = validate_date(date_str)
        valid_cat = validate_category(category)
        valid_amt = validate_amount(amount_input)
    except ValueError as err:
        return False, f"Error: {err}"

    record = {"date": valid_date, "category": valid_cat, "amount": valid_amt}
    expenses.append(record)
    save_msg = save_expenses(expenses, csv_path=csv_path)
    return (
        True,
        f"Success: Added [{valid_date} | {valid_cat} | Rs. {valid_amt:.2f}]. {save_msg}",
    )


def view_expenses(expenses: list[dict]) -> None:
    """Display all recorded expenses in a formatted table."""
    print("\n=== All Recorded Expenses ===")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'No.':<4} {'Date':<12} {'Category':<16} {'Amount':>12}")
    print("-" * 47)
    total = 0.0
    for idx, item in enumerate(expenses, start=1):
        amt = float(item["amount"])
        total += amt
        print(f"{idx:<4} {item['date']:<12} {item['category']:<16} Rs. {amt:>8.2f}")
    print("-" * 47)
    print(f"Total ({len(expenses)} records): Rs. {total:.2f}")


def get_category_totals(expenses: list[dict]) -> dict[str, float]:
    """Compute total spending per category sorted from highest to lowest."""
    totals: dict[str, float] = {}
    for item in expenses:
        cat = str(item["category"])
        totals[cat] = round(totals.get(cat, 0.0) + float(item["amount"]), 2)
    return dict(sorted(totals.items(), key=lambda kv: kv[1], reverse=True))


def display_category_summary(expenses: list[dict]) -> None:
    """Print category-wise spending totals."""
    print("\n=== Category-Wise Spending Summary ===")
    totals = get_category_totals(expenses)
    if not totals:
        print("No expenses available to summarize.")
        return

    grand_total = round(sum(totals.values()), 2)
    print(f"{'Category':<18} {'Total Spent':>14} {'Share':>9}")
    print("-" * 43)
    for cat, amt in totals.items():
        pct = (amt / grand_total) * 100 if grand_total else 0.0
        print(f"{cat:<18} Rs. {amt:>10.2f} {pct:>7.1f}%")
    print("-" * 43)
    print(f"{'Overall Total':<18} Rs. {grand_total:>10.2f}")


def get_monthly_summary(expenses: list[dict], year: int, month: int) -> dict:
    """Calculate monthly total, highest category, calendar-day average, and breakdown."""
    if not (1 <= month <= 12):
        raise ValueError("Month must be between 1 and 12.")

    prefix = f"{year:04d}-{month:02d}-"
    monthly_items = [item for item in expenses if str(item["date"]).startswith(prefix)]
    days_in_month = calendar.monthrange(year, month)[1]
    month_label = f"{calendar.month_name[month]} {year}"

    category_totals = get_category_totals(monthly_items)
    total_spent = round(sum(category_totals.values()), 2)
    avg_per_day = round(total_spent / days_in_month, 2)
    highest_category = next(iter(category_totals.items()), None)

    return {
        "month_label": month_label,
        "days_in_month": days_in_month,
        "expense_count": len(monthly_items),
        "total_spent": total_spent,
        "highest_category": highest_category,
        "avg_per_day": avg_per_day,
        "category_totals": category_totals,
    }


def display_monthly_summary(expenses: list[dict], year: int, month: int) -> None:
    """Print a detailed monthly spending summary for the selected year and month."""
    summary = get_monthly_summary(expenses, year, month)
    print(f"\n=== Monthly Summary: {summary['month_label']} ===")
    print(f"Calendar Days in Month : {summary['days_in_month']}")
    print(f"Expenses Recorded      : {summary['expense_count']}")
    print(f"Total Amount Spent     : Rs. {summary['total_spent']:.2f}")

    if summary["highest_category"]:
        top_cat, top_amt = summary["highest_category"]
        print(f"Highest Category       : {top_cat} (Rs. {top_amt:.2f})")
    else:
        print("Highest Category       : None (no expenses for this month)")

    print(
        f"Average Spending / Day : Rs. {summary['avg_per_day']:.2f} "
        f"(across all {summary['days_in_month']} calendar days)"
    )

    if summary["category_totals"]:
        print("\nCategory-Wise Breakdown:")
        for cat, amt in summary["category_totals"].items():
            print(f"  - {cat:<15}: Rs. {amt:>9.2f}")


def parse_year_month(ym_str: str) -> tuple[int, int]:
    """Parse YYYY-MM input into (year, month) integers."""
    cleaned = ym_str.strip()
    try:
        parsed = datetime.strptime(cleaned, "%Y-%m")
    except ValueError as exc:
        raise ValueError("Invalid month format. Please enter YYYY-MM (e.g., 2026-11).") from exc
    return parsed.year, parsed.month


def run_cli_menu(csv_path: str | Path = DEFAULT_CSV_PATH) -> None:
    """Run the interactive menu-driven Expense Tracker application."""
    print("=== Personal Expense Tracker ===")
    expenses, load_msg = load_expenses(csv_path)
    print(load_msg)

    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Monthly Summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            date_in = input("Enter date (YYYY-MM-DD): ")
            cat_in = input("Enter category (e.g., Food, Travel, Bills): ")
            amt_in = input("Enter amount: ")
            _, msg = add_expense(expenses, date_in, cat_in, amt_in, csv_path=csv_path)
            print(msg)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            display_category_summary(expenses)
        elif choice == "4":
            ym_in = input("Enter month and year (YYYY-MM): ")
            try:
                yr, mo = parse_year_month(ym_in)
                display_monthly_summary(expenses, yr, mo)
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "5":
            print(save_expenses(expenses, csv_path=csv_path))
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Error: Invalid menu choice. Please select an option between 1 and 5.")


if __name__ == "__main__":
    run_cli_menu()
