import json
from datetime import datetime
from collections import defaultdict


# --- File Handling ---

def load_expenses(filename="expenses.json"):
    """Loads expense data from a JSON file."""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # Return an empty list if the file doesn't exist
    except json.JSONDecodeError:
        print("Error: Could not decode JSON from the expense file. Starting with an empty list.")
        return []


def save_expenses(expenses, filename="expenses.json"):
    """Saves expense data to a JSON file."""
    with open(filename, 'w') as f:
        json.dump(expenses, f, indent=4)
    print("Expenses saved successfully!")


# --- Expense Management ---

def add_expense(expenses):
    """Allows the user to add a new expense."""
    while True:
        try:
            amount = float(input("Enter amount: ₹"))
            if amount <= 0:
                print("Amount must be positive. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    category = input("Enter category (e.g., Food, Transport, Entertainment): ").strip().title()

    # Optional: Allow user to enter date or default to today
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_input:
        try:
            datetime.strptime(date_input, "%Y-%m-%d")  # Validate date format
            date = date_input
        except ValueError:
            print("Invalid date format. Using today's date.")
            date = datetime.now().strftime("%Y-%m-%d")
    else:
        date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }
    expenses.append(expense)
    print("Expense added successfully!")


# --- Viewing Summaries ---

def view_summaries(expenses):
    """Provides various spending summaries to the user."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    while True:
        print("\n--- View Summaries ---")
        print("1. Total spending by category")
        print("2. Total overall spending")
        print("3. Spending over time (Daily/Monthly)")
        print("4. Back to main menu")

        summary_choice = input("Enter your choice: ")

        if summary_choice == '1':
            summarize_by_category(expenses)
        elif summary_choice == '2':
            total_overall_spending(expenses)
        elif summary_choice == '3':
            spending_over_time(expenses)
        elif summary_choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")


def summarize_by_category(expenses):
    """Calculates and displays total spending for each category."""
    category_totals = defaultdict(float)
    for expense in expenses:
        category_totals[expense["category"]] += expense["amount"]

    print("\n--- Total Spending by Category ---")
    if not category_totals:
        print("No expenses categorized yet.")
        return
    for category, total in sorted(category_totals.items()):
        print(f"{category}: ₹{total:.2f}")


def total_overall_spending(expenses):
    """Calculates and displays the total spending across all categories."""
    total = sum(expense["amount"] for expense in expenses)
    print(f"\n--- Total Overall Spending ---")
    print(f"Total: ₹{total:.2f}")


def spending_over_time(expenses):
    """Displays spending summaries by day or month."""
    while True:
        print("\n--- Spending Over Time ---")
        print("1. Daily Summary")
        print("2. Monthly Summary")
        print("3. Back to summary menu")

        time_summary_choice = input("Enter your choice: ")

        if time_summary_choice == '1':
            daily_summary(expenses)
        elif time_summary_choice == '2':
            monthly_summary(expenses)
        elif time_summary_choice == '3':
            break
        else:
            print("Invalid choice. Please try again.")


def daily_summary(expenses):
    """Summarizes spending for each day."""
    daily_totals = defaultdict(float)
    for expense in expenses:
        daily_totals[expense["date"]] += expense["amount"]

    print("\n--- Daily Spending Summary ---")
    if not daily_totals:
        print("No daily expenses recorded.")
        return
    for date, total in sorted(daily_totals.items()):
        print(f"{date}: ₹{total:.2f}")


def monthly_summary(expenses):
    """Summarizes spending for each month."""
    monthly_totals = defaultdict(float)
    for expense in expenses:
        month = datetime.strptime(expense["date"], "%Y-%m-%d").strftime("%Y-%m")
        monthly_totals[month] += expense["amount"]

    print("\n--- Monthly Spending Summary ---")
    if not monthly_totals:
        print("No monthly expenses recorded.")
        return
    for month, total in sorted(monthly_totals.items()):
        print(f"{month}: ₹{total:.2f}")


# --- Main Program Loop ---

def main():
    """Main function to run the expense tracker."""
    expenses = load_expenses()

    while True:
        print("\n--- Personal Expense Tracker Menu ---")
        print("1. Add an expense")
        print("2. View summaries")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_expense(expenses)
            save_expenses(expenses)  # Save after adding an expense
        elif choice == '2':
            view_summaries(expenses)
        elif choice == '3':
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
