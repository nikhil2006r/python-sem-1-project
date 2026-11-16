# Simple Banking System
# Developed for Programming Fundamentals and Logic Building Using Python

import os

# File to store account records
FILENAME = "bank.txt"


def load_accounts():
  """Loads account data from bank.txt into a dictionary."""
  accounts = {}
  if os.path.exists(FILENAME):
    file = open(FILENAME, "r")
    for line in file:
      parts = line.strip().split(",")
      if len(parts) == 3:
        acc_no = int(parts[0])
        name = parts[1]
        balance = float(parts[2])
        accounts[acc_no] = {"name": name, "balance": balance}
    file.close()
  return accounts


def save_accounts(accounts):
  """Saves current account dictionary back to bank.txt."""
  file = open(FILENAME, "w")
  for acc_no in accounts:
    name = accounts[acc_no]["name"]
    balance = accounts[acc_no]["balance"]
    file.write(str(acc_no) + "," + name + "," + str(balance) + "\n")
  file.close()


def create_account(accounts):
  """Creates a new account with a unique account number starting from 1001."""
  name = input("Name: ")
  try:
    deposit = float(input("Opening deposit: "))
  except ValueError:
    print("Invalid amount entered.")
    return

  # Auto-increment account numbers starting from 1001
  if len(accounts) == 0:
    acc_no = 1001
  else:
    acc_no = max(accounts.keys()) + 1

  accounts[acc_no] = {"name": name, "balance": deposit}
  save_accounts(accounts)
  print(f"Account created. A/C No: {acc_no} | Balance: {int(deposit)}")


def deposit_money(accounts):
  """Deposits money into an existing account."""
  try:
    acc_no = int(input("Enter Account Number: "))
    amount = float(input("Enter amount to deposit: "))
  except ValueError:
    print("Invalid input.")
    return

  if acc_no in accounts:
    if amount > 0:
      accounts[acc_no]["balance"] += amount
      save_accounts(accounts)
      print(
          f"Deposit successful. New Balance:"
          f" {int(accounts[acc_no]['balance'])}"
      )
    else:
      print("Deposit amount must be positive.")
  else:
    print(f"Account {acc_no} not found.")


def withdraw_money(accounts):
  """Withdraws money ensuring the minimum balance of Rs. 500 remains."""
  try:
    acc_no = int(input("Enter Account Number: "))
    amount = float(input("Enter amount to withdraw: "))
  except ValueError:
    print("Invalid input.")
    return

  if acc_no in accounts:
    current_bal = accounts[acc_no]["balance"]
    # Enforcing the minimum balance rule of Rs. 500
    if current_bal - amount >= 500:
      accounts[acc_no]["balance"] -= amount
      save_accounts(accounts)
      print(f"Withdrawal successful. Balance: {int(accounts[acc_no]['balance'])}")
    else:
      print(
          "Withdrawal failed. Account must maintain a minimum balance of Rs."
          " 500."
      )
  else:
    print(f"Account {acc_no} not found.")


def transfer_money(accounts):
  """Transfers money between two accounts."""
  try:
    from_acc = int(input("Enter Your Account Number: "))
    to_acc = int(input("Enter Target Account Number: "))
    amount = float(input("Enter amount to transfer: "))
  except ValueError:
    print("Invalid input.")
    return

  if to_acc not in accounts:
    print(f"Account {to_acc} not found. Transfer cancelled.")
    return

  if from_acc not in accounts:
    print(f"Account {from_acc} not found.")
    return

  # Check sender minimum balance
  if accounts[from_acc]["balance"] - amount >= 500:
    accounts[from_acc]["balance"] -= amount
    accounts[to_acc]["balance"] += amount
    save_accounts(accounts)
    print("Transfer successful.")
    print(
        f"{to_acc} balance: {int(accounts[to_acc]['balance'])} | {from_acc}"
        f" balance: {int(accounts[from_acc]['balance'])}"
    )
  else:
    print("Transfer cancelled. Insufficient balance to maintain Rs. 500 limit.")


def balance_enquiry(accounts):
  """Checks and displays account balance."""
  try:
    acc_no = int(input("Account Number: "))
  except ValueError:
    print("Invalid input.")
    return

  if acc_no in accounts:
    bal = accounts[acc_no]["balance"]
    print(
        f"Account {acc_no} has balance"
        f" {int(bal) if str(bal).endswith('.0') else bal}"
    )
  else:
    print(f"Account {acc_no} not found.")


def main():
  accounts = load_accounts()
  while True:
    print("\n--- Simple Banking System ---")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Balance enquiry")
    print("6. Exit")

    choice = input("Select menu option (1-6): ")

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
