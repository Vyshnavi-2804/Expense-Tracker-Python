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