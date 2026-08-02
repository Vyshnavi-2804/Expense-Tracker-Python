import csv
import matplotlib.pyplot as plt

def generate_charts():

    categories = {}
    
    with open("expenses.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            category = row[1]
            amount = float(row[3])

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    plt.figure(figsize=(6,6))

    plt.pie(
        categories.values(),
        labels=categories.keys(),
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution by Category")

    plt.show()

    plt.figure(figsize=(7,5))

    plt.bar(
        categories.keys(),
        categories.values()
    )

    plt.title("Category-wise Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")

    plt.show()