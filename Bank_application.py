import string as st
from getpass import getpass

def valid_password(password):
    if len(password) >= 8:
        upper = digit = special = space = 0

        for ch in password:
            if ch.isupper():
                upper += 1
            elif ch.isdigit():
                digit += 1
            elif ch.isspace():
                space += 1
            elif ch in st.punctuation:
                special += 1

        if upper > 0 and digit > 0 and special > 0 and space == 0:
            return True
    return False


data = {}
key = 1001


def signup():
    global key
    print("\n--- Signup ---")
    user = input("Enter Username: ")

    password = getpass("Enter Password: ")
    again = getpass("Re-enter Password: ")

    if password != again:
        print("Passwords do not match!")
        return

    if not valid_password(password):
        print("Password must be 8+ chars, 1 uppercase, 1 digit, 1 special, no spaces")
        return

    try:
        balance = int(input("Enter Initial Balance (>=2000): "))
    except ValueError:
        print("Invalid amount!")
        return

    if balance < 2000:
        print("Minimum balance is 2000")
        return

    data[key] = {"Name": user, "Password": password, "Balance": balance}
    print(f"Account Created Successfully! Account No: {key}")
    key += 1


def login():
    print("\n--- Login ---")
    try:
        ac_no = int(input("Enter Account Number: "))
    except ValueError:
        print("Invalid account number")
        return

    if ac_no not in data:
        print("Account does not exist")
        return

    password = getpass("Enter Password: ")
    if password != data[ac_no]["Password"]:
        print("Wrong password")
        return

    print("Login Successful!")

    while True:
        print("\n1.Credit\n2.Debit\n3.Change Password\n4.Check Balance\n5.Show Details\n6.Logout")
        choice = input("Enter choice: ")

        if choice == "1":
            amt = int(input("Amount to credit: "))
            data[ac_no]["Balance"] += amt
            print("Amount credited")

        elif choice == "2":
            amt = int(input("Amount to debit: "))
            if amt <= data[ac_no]["Balance"]:
                data[ac_no]["Balance"] -= amt
                print("Amount debited")
            else:
                print("Insufficient balance")

        elif choice == "3":
            new_pass = getpass("New Password: ")
            if valid_password(new_pass):
                data[ac_no]["Password"] = new_pass
                print("Password changed")
            else:
                print("Weak password")

        elif choice == "4":
            print(f"Balance: {data[ac_no]['Balance']}")

        elif choice == "5":
            print("\n--- Account Details ---")
            print("Name:", data[ac_no]["Name"])
            print("Account No:", ac_no)
            print("Balance:", data[ac_no]["Balance"])

        elif choice == "6":
            print("Logged out")
            break
        else:
            print("Invalid choice")


def forgot_password():
    print("\n--- Forgot Password ---")
    try:
        ac_no = int(input("Account Number: "))
    except ValueError:
        print("Invalid input")
        return

    if ac_no not in data:
        print("Account not found")
        return

    uname = input("Enter Username: ")
    if uname != data[ac_no]["Name"]:
        print("Username mismatch")
        return

    new_pass = getpass("New Password: ")
    if valid_password(new_pass):
        data[ac_no]["Password"] = new_pass
        print("Password reset successful")
    else:
        print("Weak password")


def main():
    while True:
        print("\n=== BANK APPLICATION ===")
        print("1.Login\n2.Signup\n3.Forgot Password\n4.Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            login()
        elif choice == "2":
            signup()
        elif choice == "3":
            forgot_password()
        elif choice == "4":
            print("Thank you!")
            break
        else:
            print("Invalid choice")


main()
