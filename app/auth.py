from .utils import hash_password, verify_password   


def register():
    username = input("Enter your username: ").strip().lower()
    password = input("Enter your password: ").strip()

    if not username or not password:
        print("Username and password cannot be empty.")
        return
    
    if len(password) <6:
        print("Password must be at least 6 characters long.")
        return
    
    try:
        with open("users.txt", "r") as file:
            for line in file:
                stored_username = line.strip().split(",")[0]
                if stored_username == username:
                    print("Username already exists. Please choose a different username.")
                    return
    except FileNotFoundError:
        pass

    hashed_password = hash_password(password)

    print("Registration successful!")

    with open("users.txt", "a") as file:
        file.write(f"{username},{hashed_password.decode()}\n")
    
    


def login():
    username = input("Enter your username: ").lower().strip()
    password = input("Enter your password: ").strip()

    attempts = 3  # maximum attempts allowed

    try:
        with open("users.txt", "r") as file:
            for line in file:
                stored_username, stored_hashed_password = line.strip().split(",")

                if stored_username == username:

                    # Username found → check password with attempts
                    while attempts > 0:
                        if verify_password(password, stored_hashed_password.encode()):
                            print("Login successful!")
                            return
                        else:
                            attempts -= 1
                            if attempts == 0:
                                print("Too many failed attempts. Access denied.")
                                return
                            print(f"Incorrect password. Attempts left: {attempts}")
                            password = input("Enter your password again: ").strip()

                    return

        print("Username not found.")

    except FileNotFoundError:
        print("No users registered yet. Please register first.")