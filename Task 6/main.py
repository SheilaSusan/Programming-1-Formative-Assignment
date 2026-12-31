import json

class Transaction:
    def __init__(self, date, amount, category, description, type):
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description
        self.type = type

class BudgetTracker:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
    #     self.save_transaction()

    # def save_transaction(self):
    #     with open("transactions.json", "w") as f:
    #         json.dump([vars(txn) for txn in self.transactions], f, indent=4)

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



# Load transactions from JSON file
# with open("transactions.json", "r") as f:
#     transactions = json.load(f)

def show_menu():
    #displays the menu and prompts user for choice input
    print("1. Add income")
    print("2. Add expense")
    print("3. List transactions")
    print("4. Show summary")    
    print("0. Exit")

    choice = input("Choose an option (0-4): ")

    return choice

def add_income(tracker):
    #Adds income
    print("Welcome to add income. Please fill in the details below:")
    
    date = input("Enter the date (e.g., 1st January 2026): ").strip()
    
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Please enter a valid number")
        return
    
    if amount <= 0:
        print("Amount must be a positive number.")
        return
    
    category = input("Enter the category(e.g., Salary, Stipend): ").strip()
    description = input("Enter the description: ").strip()

    # Add and save updated transactions
    transaction = Transaction(date, amount, category, description, "Income")
    tracker.add_transaction(transaction)

    print("Income added successfully.")


def add_expense(tracker):
    #Adds expenses
    print("Welcome to expense. Please fill in the details below:")
    
    date = input("Enter the date (e.g., 1st January 2026): ").strip()
   
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Please enter a valid number")
        return
   
    if amount <= 0:
        print("Amount must be a positive number.")
        return
    
    category = input("Enter the category(e.g., Entertainment, Food): ").strip()
    description = input("Enter the description: ").strip()

    # Add and save updated transactions
    transaction = Transaction(date, amount, category, description, "Expense")
    tracker.add_transaction(transaction)

    print("Expense added successfully.")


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