import csv
import os

def add_expense():

    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    amount = input("Enter Amount: ")

    file_empty = (
        not os.path.exists("expenses.csv")
        or os.path.getsize("expenses.csv") == 0
    )

    with open("expenses.csv", "a", newline="") as file:

        writer = csv.writer(file)

        if file_empty:
            writer.writerow(["Date", "Category", "Description", "Amount"])

        writer.writerow([date, category, description, amount])

    print("\nExpense added successfully!")


def view_expenses():

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        print("\n========== ALL EXPENSES ==========\n")

        for row in reader:
            print(f"{row[0]:<15}{row[1]:<15}{row[2]:<20}{row[3]:<10}")

def search_expense():

    category = input("Enter category to search: ")

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        found = False

        print("\n========== SEARCH RESULTS ==========\n")

        for row in reader:

            if row[1].lower() == category.lower():

                print(f"{row[0]:<15}{row[1]:<15}{row[2]:<20}{row[3]:<10}")

                found = True

        if not found:
            print("No expense found.")

def search_expense():

    category = input("Enter category to search: ")

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        found = False

        print("\n========== SEARCH RESULTS ==========\n")

        next(reader)  # Skip the header row

        print(f"{'Date':<15}{'Category':<15}{'Description':<20}{'Amount':<10}")
        print("-" * 60)

        for row in reader:

            if row[1].lower() == category.lower():

                print(f"{row[0]:<15}{row[1]:<15}{row[2]:<20}{row[3]:<10}")

                found = True

        if not found:
            print("No expense found.")

def delete_expense():

    description = input("Enter description to delete: ")

    rows = []

    deleted = False

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[2].lower() == description.lower() and not deleted:
                deleted = True
                continue

            rows.append(row)

    with open("expenses.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if deleted:
        print("\nExpense deleted successfully!")
    else:
        print("\nExpense not found.")

def show_statistics():

    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        amounts = []

        for row in reader:
            amounts.append(float(row[3]))

        if len(amounts) == 0:
            print("No expenses found.")
            return

        total = sum(amounts)
        highest = max(amounts)
        lowest = min(amounts)
        average = total / len(amounts)

        print("\n========== EXPENSE STATISTICS ==========\n")

        print(f"Total Expenses     : ₹{total:.2f}")
        print(f"Number of Expenses : {len(amounts)}")
        print(f"Highest Expense    : ₹{highest:.2f}")
        print(f"Lowest Expense     : ₹{lowest:.2f}")
        print(f"Average Expense    : ₹{average:.2f}")