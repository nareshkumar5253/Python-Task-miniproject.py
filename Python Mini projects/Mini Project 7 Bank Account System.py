account = {}

# Create Account
def create_account():
    name = input("Enter name: ")
    balance = float(input("Enter initial balance: "))
    account["name"] = name
    account["balance"] = balance
    print("Account created!\n")


# Deposit Money
def deposit():
    amt = float(input("Enter amount to deposit: "))
    account["balance"] += amt
    print("Amount deposited!\n")


# Withdraw Money
def withdraw():
    amt = float(input("Enter amount to withdraw: "))
    if amt <= account["balance"]:
        account["balance"] -= amt
        print("Amount withdrawn!\n")
    else:
        print("Insufficient balance!\n")


# Check Balance
def check_balance():
    print(f"Name: {account.get('name')}")
    print(f"Balance: {account.get('balance')}\n")


# Menu
while True:
    print("1.Create  2.Deposit  3.Withdraw  4.Balance  5.Exit")
    ch = input("Choice: ")

    if ch == "1":
        create_account()
    elif ch == "2":
        deposit()
    elif ch == "3":
        withdraw()
    elif ch == "4":
        check_balance()
    elif ch == "5":
        break
    else:
        print("Wrong choice\n")