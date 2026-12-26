import json


transactions = [
    {"date": "12th January 2026", "amount": 500.0, "category": "Entertainment", "description": "Jumanji tickets", "type": "Expense"},
    {"date": "25th September 2026", "amount": 1500.0, "category": "Food", "description": "Grocery shopping", "type": "Expense"},
    {"date": "1st April 2026", "amount": 10000.0, "category": "Stipend", "description": "Student monthly stipend", "type": "Income"}
] 

def show_menu():
    #displays the menu and prompts user for choice input
    print("1. Add income")
    print("2. Add expense")
    print("3. List transactions")
    print("4. Show summary")    
    print("0. Exit")

    choice = input("Choose an option (0-4): ")

    return choice

def add_income():
    #Adds income
    print("Add income selected - coming soon")

def add_expense():
    #Adds expenses
    print("Add expense selected - coming soon")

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
            add_income()
        elif choice == '2':
            add_expense()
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