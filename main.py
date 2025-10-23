from expenses import ExpenseTracker

def main():
    tracker = ExpenseTracker()

    while True:
        print("""
======== Daily Expense Tracker ========
1. Add new expense
2. View all expenses
3. Generate summary report
4. Exit
=======================================
""")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            amount = input("Enter amount (Ksh): ").strip()
            category = input("Enter category (e.g. Food, Transport): ").strip()
            note = input("Enter short note (optional): ").strip()
            tracker.add_expense(amount, category, note)
        elif choice == "2":
            tracker.show_all_expenses()
        elif choice == "3":
            tracker.generate_summary()
        elif choice == "4":
            print("👋 Exiting Expense Tracker...")
            break
        else:
            print("⚠️ Invalid choice, try again.")

if __name__ == "__main__":
    main()
