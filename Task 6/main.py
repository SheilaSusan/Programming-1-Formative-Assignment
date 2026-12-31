import json
import os
from datetime import datetime
from transaction import Expense, Income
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

    def show_summary(self):
        total_income = 0
        total_expense = 0

        for transaction in self.transactions:
            if transaction.type == "Income":
                total_income += transaction.amount
            elif transaction.type == "Expense":
                total_expense += transaction.amount

        balance = total_income - total_expense

        print(f"Total Income: ${total_income:.2f}")
        print(f"Total Expense: ${total_expense:.2f}")
        print(f"Balance: ${balance:.2f}")


def show_menu():
    #displays the menu and prompts user for choice input
    print("1. Add income")
    print("2. Add expense")
    print("3. List transactions")
    print("4. Show summary")    
    print("0. Exit")

    choice = input("Choose an option (0-4): ")

    return choice
def add_transaction(tracker, transaction_type):
    #Adds transaction based on the type of transaction
    types = {
        "Income": (Income, "Salary, Stipend"),
        "Expense": (Expense, "Food, Transport")
    }

    if transaction_type not in types:
        print("Invalid transaction type.")
        return

    transaction_class, example = types[transaction_type]

    #Validates the date input
    while True:
        #Allows user to input a date
        date_input = input("Enter the date (YYYY-MM-DD) or press Enter for today: ").strip()
        if not date_input:
            #Gets the date for now and formats it in YYYY-MM-DD
            date = datetime.now().strftime("%Y-%m-%d")
            break
        try:
            #Checks if the date input is a real date in the correct format
            datetime.strptime(date_input, "%Y-%m-%d")
            date = date_input
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    #Validates the amount input
    while True:
        try:
            amount = float(input("Enter the amount: "))
            if amount <= 0:
                print("Amount must be a positive number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
   
    category = input(f"Enter the category(e.g., {example}): ").strip()
    description = input("Enter the description: ").strip()
        
    transaction = transaction_class(date, amount, category, description)
    

    tracker.add_transaction(transaction)
    print(f"{transaction.type} added successfully.")

def add_income(tracker):
    #Adds income
    add_transaction(tracker, "Income")


def add_expense(tracker):
    #Adds expenses
    add_transaction(tracker, "Expense")


def main():
    tracker = BudgetTracker()
    #Displays the welcome message
    print("Welcome to your personal budget tracker.\nWhat would you like to do today?")

    while True:
        #Loops over show_menu() until user chooses to exit
        choice = show_menu()

        if choice == '1':
            add_income(tracker)
        elif choice == '2':
            add_expense(tracker)
        elif choice == '3':
            tracker.list_transactions()
        elif choice == '4':
            tracker.show_summary()
        elif choice == '0':
            print("Thank you for using Personal Budget Tracker.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()