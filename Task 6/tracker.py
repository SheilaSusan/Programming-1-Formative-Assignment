import json
import os
from expense import Expense
from income import Income

class BudgetTracker:
    def __init__(self):
        self.filename="transactions.json"
        self.transactions = self.load_transactions()

    def add_transaction(self, transaction):        
        self.transactions.append(transaction)
        self.save_transaction()

    def save_transaction(self):
        with open("transactions.json", "w") as f:
            json.dump([vars(txn) for txn in self.transactions], f, indent=4)

    def load_transactions(self):
        #Checks if transaction.json exists, if not returns an empty array
        if not os.path.exists(self.filename):
            return []

        #Opens the file in read mode and converts it to  Python list of dictionaries
        with open("transactions.json", "r") as f:
            data = json.load(f)

        transactions = []
        for item in data:
            if item["type"] == "Income":
                new_transaction = Income(item["date"], item["amount"], item["category"], item["description"])
            else:
                new_transaction = Expense(item["date"], item["amount"], item["category"], item["description"])

            transactions.append(new_transaction)

        return transactions


    def list_transactions(self):
        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            print(f"Date: {transaction.date}")
            print(f"Amount: {transaction.amount}")
            print(f"Category: {transaction.category}")
            print(f"Description: {transaction.description}")
            print(f"Type: {transaction.type}")
            print("---------------------------------")

    def totals(self):
        total_income = 0
        total_expense = 0

        for transaction in self.transactions:
            if transaction.type == "Income":
                total_income += transaction.amount
            elif transaction.type == "Expense":
                total_expense += transaction.amount

        return total_income, total_expense
    
    def get_balance(self):
        total_income, total_expense = self.totals()
        return total_income - total_expense
    
    def show_summary(self):
        total_income, total_expense = self.totals()
        balance = total_income - total_expense

        print(f"Total Income: ${total_income:.2f}")
        print(f"Total Expense: ${total_expense:.2f}")
        print(f"Balance: ${balance:.2f}")

        

