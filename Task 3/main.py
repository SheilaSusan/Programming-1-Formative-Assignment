def welcome_message():
    print("Welcome to your personal budget tracker.\nWhat would you like to do today?")

def show_menu():
    print("1. Add income")
    print("2. Add expense")
    print("3. List transactions")
    print("4. Show summary")    
    print("0. Exit")

def add_income():
    print("Add income selected - coming soon")

def add_expense():
    print("Add expense selected - coming soon")

def list_transactions():
    print("List transactions selected - coming soon")

def show_summary():
    print("Show summary selected - coming soon")

def main():
    while True:
        show_menu()

        choice = input("Choose an option (0-4): ")

        if choice == '1':
            add_income()
        elif choice == '2':
            add_expense()
        elif choice == '3':
            list_transactions()
        elif choice == '4':
            show_summary()
        elif choice == '0':
            print("Thank you for using Personal Budget Tracker.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

welcome_message()
main()