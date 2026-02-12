from app.auth import register, login

running = True
while running:

    print("---User Authentication System---")
    print()
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Exiting the program...")
        running = False
    
    else:
        print("Invalid choice. Please try again.")
        