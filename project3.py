import csv
import os

# Personal Expense Tracker

FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])


# Add New Expense
def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category (Food/Travel/Shopping/Bills): ")
    description = input("Enter description: ")

    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break
        except ValueError:
            print("Please enter a valid amount.")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("\nExpense added successfully!")


# View All Expenses
def view_expenses():
    print("\n--- All Expenses ---")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        found = False

        for row in reader:
            print(row)
            found = True

        if not found:
            print("No expenses found.")
            # Filter Expenses by Category
def filter_expenses():
    print("\n--- Filter Expenses ---")

    search_category = input("Enter category to search: ").strip().lower()

    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[1].strip().lower() == search_category:
                print(row)
                found = True

    if not found:
        print("No expenses found in this category.")


# Category Summary
def category_summary():
    print("\n--- Category Summary ---")

    summary = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1]

            # Find the numeric amount
            amount = None

            for value in row[2:]:
                try:
                    amount = float(value)
                except ValueError:
                    continue

            if amount is None:
                continue

            if category in summary:
                summary[category] += amount
            else:
                summary[category] = amount

    if not summary:
        print("No expenses available.")
    else:
        for category, total in summary.items():
            print(f"{category}: Rs. {total:.2f}")

# Main Menu
def main():
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run Program
if __name__ == "__main__":
    main()