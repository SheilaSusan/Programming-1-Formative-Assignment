def welcome_message():
    print("Welcome to your personal budget tracker.\nWhat would you like to do today?")

def menu():
    while True:
        print("1. Add income")
        print("2. Add expense")
        print("3. List transactions")
        print("4. Show summary")
        print("0. Exit")

        choice = input("Choose an option (0-4): ")

        if choice == '1':
            print("Add income selected - coming soon")
        elif choice == '2':
            print("Add expense selected - coming soon")
        elif choice == '3':
            print("List transactions selected - coming soon")
        elif choice == '4':
            print("Show summary selected - coming soon")
        elif choice == '0':
            print("Thank you for using Personal Budget Tracker.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

welcome_message()
menu()