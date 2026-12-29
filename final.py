# ExpenseFlow - Personal Expense Tracker
# Phase 1: Basic expense manager
# Concepts: variables, input, strings, if/elif/else, while, for,
# lists, functions, return, and break.

expenses = []


def add_expense():
    """Ask for an expense and add it to the expenses list."""
    print("\n--- Add Expense ---")

    description = input("Enter expense description: ").strip()

    if description == "":
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Enter expense amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number for the amount.")
        return

    expense = {
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    print(f"Expense added successfully: {description} - ₹{amount:.2f}")


def view_expenses():
    """Display all expenses stored so far."""
    print("\n--- All Expenses ---")

    if len(expenses) == 0:
        print("No expenses have been added yet.")
        return

    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. {expense['description']} "
            f"- ₹{expense['amount']:.2f}"
        )


def calculate_total():
    """Calculate and display the total amount spent."""
    print("\n--- Total Expenses ---")

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total amount spent: ₹{total:.2f}")
    return total


def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 35)
    print("       EXPENSEFLOW TRACKER")
    print("=" * 35)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Exit")
    print("=" * 35)


def main():
    """Run the application menu."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_total()

        elif choice == "4":
            print("\nThank you for using ExpenseFlow. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
