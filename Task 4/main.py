import json

# Load transactions from JSON file
with open("transactions.json", "r") as f:
    transactions = json.load(f)

def show_menu():
    #displays the menu and prompts user for choice input
    print("1. Add income")
    print("2. Add expense")
    print("3. List transactions")
    print("4. Show summary")    
    print("0. Exit")

    choice = input("Choose an option (0-4): ")

    return choice

def add_income(transactions):
    #Adds income
    print("Welcome to add income. Please fill in the details below:")
    date = input("Enter the date (e.g., 1st January 2026): ").strip()
    amount = float(input("Enter the amount: "))
    if amount <= 0:
        print("Amount must be a positive number.")
        return
    category = input("Enter the category(e.g., Salary, Stipend): ").strip()
    description = input("Enter the description: ").strip()

    transaction = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description,
        "type": "Income"
    }
    transactions.append(transaction)

    # Save updated transactions to JSON file
    with open("transactions.json", "w") as f:
        json.dump(transactions, f, indent=4)

    print("Income added successfully.")


def add_expense(transactions):
    #Adds expenses
    print("Welcome to add expense. Please fill in the details below:")
    date = input("Enter the date (e.g., 1st January 2026): ").strip()
    amount = float(input("Enter the amount: "))
    if amount <= 0:
        print("Amount must be a positive number.")
        return
    category = input("Enter the category(e.g., Entertainment, Food): ").strip()
    description = input("Enter the description: ").strip()

    transaction = {
        "date": date,
        "amount": amount,
        "category": category,
        "description": description,
        "type": "Expense"
    }
    transactions.append(transaction)

    # Save updated transactions to JSON file
    with open("transactions.json", "w") as f:
        json.dump(transactions, f, indent=4)

    print("Expense added successfully.")

def list_transactions(transactions):
    #Lists transactions
    if not transactions:
        print("No transactions found.")
        return

    print(json.dumps(transactions, indent=4))

def show_summary():
    #Shows summary
    print("Show summary selected - coming soon")

def main():
    #Displays the welcome message
    print("Welcome to your personal budget tracker.\nWhat would you like to do today?")

    while True:
        #Loops over show_menu() until user chooses to exit
        choice = show_menu()

        if choice == '1':
            add_income(transactions)
        elif choice == '2':
            add_expense(transactions)
        elif choice == '3':
            list_transactions(transactions)
        elif choice == '4':
            show_summary()
        elif choice == '0':
            print("Thank you for using Personal Budget Tracker.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()