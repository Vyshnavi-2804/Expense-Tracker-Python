from expense import add_expense, view_expenses, search_expense
while True:

    print("=" * 40)
    print("      PERSONAL EXPENSE TRACKER")
    print("=" * 40)

    print("\nChoose an option:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Show Statistics")
    print("6. Generate Charts")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_expense()

    elif choice == "4":
        print("\nDelete Expense selected")

    elif choice == "5":
        print("\nStatistics selected")

    elif choice == "6":
        print("\nCharts selected")

    elif choice == "7":
        print("\nThank you for using Expense Tracker.")
        break

    else:
        print("\nInvalid choice")

    input("\nPress Enter to continue...")