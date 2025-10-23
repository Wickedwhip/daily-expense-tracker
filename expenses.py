import json
import os
from datetime import datetime

class ExpenseTracker:
    def __init__(self, data_file="expenses.json"):
        self.data_file = data_file
        self.expenses = self.load_expenses()

    def load_expenses(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as file:
                return json.load(file)
        return []

    def save_expenses(self):
        with open(self.data_file, "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self, amount, category, note=""):
        expense = {
            "amount": float(amount),
            "category": category,
            "note": note,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.expenses.append(expense)
        self.save_expenses()
        print(f"✅ Expense of Ksh {amount} added under '{category}'.")

    def show_all_expenses(self):
        if not self.expenses:
            print("⚠️ No expenses recorded yet.")
            return
        print("\n📒 All Expenses:")
        for e in self.expenses:
            print(f" - {e['date']}: Ksh {e['amount']} | {e['category']} | {e['note']}")
        print()

    def generate_summary(self):
        if not self.expenses:
            print("⚠️ No data to summarize.")
            return
        total = sum(e["amount"] for e in self.expenses)
        print(f"\n💰 Total Expenses: Ksh {total:.2f}")
        print("📊 Category Breakdown:")
        categories = {}
        for e in self.expenses:
            categories[e["category"]] = categories.get(e["category"], 0) + e["amount"]
        for c, amt in categories.items():
            print(f" - {c}: Ksh {amt:.2f}")
        print()
