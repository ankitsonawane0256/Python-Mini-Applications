balance = 10000
correct_pin = "1234"


def check_balance():
    print("Current Balance: ₹", balance)


def deposit():
    global balance

    amount = float(input("Enter amount to deposit: "))

    if amount > 0:
        balance += amount
        print("₹", amount, "deposited successfully.")
    else:
        print("Invalid amount.")


def withdraw():
    global balance

    amount = float(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Invalid amount.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print("₹", amount, "withdrawn successfully.")


def atm():
    global correct_pin

    print("===== ATM SIMULATOR =====")

    pin = input("Enter your PIN: ")

    if pin != correct_pin:
        print("Incorrect PIN!")
        return

    print("Login successful!")

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            new_pin = input("Enter new PIN: ")
            correct_pin = new_pin
            print("PIN changed successfully.")

        elif choice == "5":
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice.")


atm()