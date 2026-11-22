import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILENAME = os.path.join(BASE_DIR, "bank.txt")
MIN_BALANCE = 500.0
START_ACCOUNT_NO = 1001


def format_amount(value):
    """Formats whole numbers cleanly (e.g., 2000.0 -> 2000) while keeping decimals if needed."""
    if float(value).is_integer():
        return str(int(value))
    return f"{value:.2f}".rstrip("0").rstrip(".")


def load_accounts():
    """Loads account records from bank.txt into a dictionary."""
    accounts = {}
    if not os.path.exists(FILENAME):
        return accounts

    with open(FILENAME, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) != 3:
                continue
            try:
                acc_no = int(parts[0].strip())
                name = parts[1].strip()
                balance = float(parts[2].strip())
                if name:
                    accounts[acc_no] = {"name": name, "balance": balance}
            except ValueError:
                continue
    return accounts


def save_accounts(accounts):
    """Saves all accounts back to bank.txt."""
    with open(FILENAME, "w", encoding="utf-8") as file:
        for acc_no in sorted(accounts.keys()):
            name = accounts[acc_no]["name"].replace(",", " ")
            balance = accounts[acc_no]["balance"]
            file.write(f"{acc_no},{name},{balance}\n")


def get_next_account_number(accounts):
    """Generates the next unique account number starting from 1001."""
    if not accounts:
        return START_ACCOUNT_NO
    return max(max(accounts.keys()) + 1, START_ACCOUNT_NO)


def read_int(prompt):
    """Safely reads an integer from user input."""
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("Invalid input. Please enter a valid whole number.")
        return None


def read_positive_float(prompt):
    """Safely reads a positive number from user input."""
    try:
        amount = float(input(prompt).strip())
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return None

    if amount <= 0:
        print("Amount must be greater than 0.")
        return None
    return amount


def create_account(accounts):
    """Creates a new bank account."""
    name = input("Name: ").strip()
    if not name:
        print("Account holder name cannot be empty.")
        return

    deposit = read_positive_float("Opening deposit: ")
    if deposit is None:
        return

    if deposit < MIN_BALANCE:
        print(f"Opening deposit must be at least Rs. {format_amount(MIN_BALANCE)}.")
        return

    acc_no = get_next_account_number(accounts)
    accounts[acc_no] = {"name": name, "balance": deposit}
    save_accounts(accounts)
    print(f"Account created. A/C No: {acc_no} | Balance: {format_amount(deposit)}")


def deposit_money(accounts):
    """Deposits money into an existing account."""
    acc_no = read_int("Enter Account Number: ")
    if acc_no is None:
        return

    if acc_no not in accounts:
        print(f"Account {acc_no} not found.")
        return

    amount = read_positive_float("Enter amount to deposit: ")
    if amount is None:
        return

    accounts[acc_no]["balance"] += amount
    save_accounts(accounts)
    print(f"Deposit successful. Balance: {format_amount(accounts[acc_no]['balance'])}")


def withdraw_money(accounts):
    """Withdraws money while enforcing the minimum balance rule."""
    acc_no = read_int("Enter Account Number: ")
    if acc_no is None:
        return

    if acc_no not in accounts:
        print(f"Account {acc_no} not found.")
        return

    amount = read_positive_float("Enter amount to withdraw: ")
    if amount is None:
        return

    current_balance = accounts[acc_no]["balance"]
    if current_balance - amount < MIN_BALANCE:
        print(
            f"Withdrawal failed. Minimum balance of Rs. {format_amount(MIN_BALANCE)} "
            "must always remain."
        )
        return

    accounts[acc_no]["balance"] = current_balance - amount
    save_accounts(accounts)
    print(f"Withdrawal successful. Balance: {format_amount(accounts[acc_no]['balance'])}")


def transfer_money(accounts):
    """Transfers money between two accounts while enforcing the minimum balance rule."""
    from_acc = read_int("Enter Your Account Number: ")
    if from_acc is None:
        return

    to_acc = read_int("Enter Target Account Number: ")
    if to_acc is None:
        return

    if to_acc not in accounts:
        print(f"Account {to_acc} not found. Transfer cancelled.")
        return

    if from_acc not in accounts:
        print(f"Account {from_acc} not found. Transfer cancelled.")
        return

    if from_acc == to_acc:
        print("Cannot transfer to the same account. Transfer cancelled.")
        return

    amount = read_positive_float("Enter amount to transfer: ")
    if amount is None:
        return

    if accounts[from_acc]["balance"] - amount < MIN_BALANCE:
        print(
            f"Transfer cancelled. Insufficient balance to maintain Rs. {format_amount(MIN_BALANCE)} "
            "minimum balance."
        )
        return

    accounts[from_acc]["balance"] -= amount
    accounts[to_acc]["balance"] += amount
    save_accounts(accounts)
    print("Transfer successful.")
    print(
        f"{to_acc} balance: {format_amount(accounts[to_acc]['balance'])} | "
        f"{from_acc} balance: {format_amount(accounts[from_acc]['balance'])}"
    )


def balance_enquiry(accounts):
    """Displays the balance of a specified account."""
    acc_no = read_int("Account Number: ")
    if acc_no is None:
        return

    if acc_no not in accounts:
        print(f"Account {acc_no} not found.")
        return

    bal = format_amount(accounts[acc_no]["balance"])
    print(f"Account {acc_no} balance: {bal}")


def display_menu():
    """Prints the main menu options."""
    print("\n--- Simple Banking System ---")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Balance enquiry")
    print("6. Exit")


def main():
    """Main application loop."""
    accounts = load_accounts()
    while True:
        display_menu()
        choice = input("Select menu option (1-6): ").strip()

        if choice == "1":
            create_account(accounts)
        elif choice == "2":
            deposit_money(accounts)
        elif choice == "3":
            withdraw_money(accounts)
        elif choice == "4":
            transfer_money(accounts)
        elif choice == "5":
            balance_enquiry(accounts)
        elif choice == "6":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
