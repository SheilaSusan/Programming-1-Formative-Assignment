from datetime import datetime
from income import Income
from expense import Expense

def add_transaction(tracker, transaction_type):
    #Adds transaction based on the type of transaction
    types = {
        "Income": (Income, "Salary, Stipend"),
        "Expense": (Expense, "Food, Transport")
    }

    if transaction_type not in types:
        print("Invalid transaction type.")
        return

    balance = tracker.get_balance()
        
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
            if transaction_type == "Expense" and amount > balance:
                print(f"Not enough money found. Please enter an amount less than or equal to ${balance:.2f}.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
   
    category = input(f"Enter the category(e.g., {example}): ").strip()
    description = input("Enter the description: ").strip()
        
    new_transaction = transaction_class(date, amount, category, description)
    

    tracker.add_transaction(new_transaction)
    print(f"{new_transaction.type} added successfully.")


def add_income(tracker):
    #Adds income
    add_transaction(tracker, "Income")


def add_expense(tracker):
    #Adds expenses
    add_transaction(tracker, "Expense")