'''Design a BankAccount class with private balance ( __balance ), protected account number, transaction history
 list, and class variables tracking total accounts and bank interest rate. Implement deposit() , withdraw()
(with overdraft protection), transfer() between two account objects, @classmethod to update interest rate, 
and @staticmethod to validate account numbers. Build an interactive CLI menu to manage multiple accounts'''


# BANK ACCOUNT MANAGEMENT SYSTEM

# 1. BankAccount Class

class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, name, account_number, balance=0):

        # Protected Variable
        self._account_number = account_number

        # Public Variable
        self.name = name

        # Private Variable
        self.__balance = balance

        # Transaction History
        self.transaction_history = []

        # Update total account count
        BankAccount.total_accounts += 1

        self.transaction_history.append(
            "Account created with balance Rs. " + str(balance)
        )

    # 2. Deposit Method
    def deposit(self, amount):

        if amount <= 0:
            print("Deposit amount must be positive!")
            return

        self.__balance += amount

        self.transaction_history.append(
            "Deposited Rs. " + str(amount)
        )

        print("Amount deposited successfully!")

    # 3. Withdraw Method with Overdraft Protection
    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive!")
            return

        if amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
            return

        self.__balance -= amount

        self.transaction_history.append(
            "Withdrawn Rs. " + str(amount)
        )

        print("Withdrawal successful!")

    # 4. Transfer Method
    def transfer(self, receiver, amount):

        if receiver is self:
            print("Cannot transfer to the same account!")
            return

        if amount <= 0:
            print("Transfer amount must be positive!")
            return

        if amount > self.__balance:
            print("Insufficient balance for transfer!")
            return

        self.__balance -= amount
        receiver.__balance += amount

        self.transaction_history.append(
            "Transferred Rs. " + str(amount) +
            " to " + receiver._account_number
        )

        receiver.transaction_history.append(
            "Received Rs. " + str(amount) +
            " from " + self._account_number
        )

        print("Money transferred successfully!")

    # 5. Display Balance
    def show_balance(self):

        print("Account Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Available Balance: Rs.", self.__balance)

    # 6. Display Transaction History
    def show_history(self):

        print("\n===== TRANSACTION HISTORY =====")

        if len(self.transaction_history) == 0:
            print("No transactions found.")
        else:
            for transaction in self.transaction_history:
                print("-", transaction)

    # 7. Class Method to Update Interest Rate
    @classmethod
    def update_interest_rate(cls, new_rate):

        if new_rate < 0:
            print("Interest rate cannot be negative!")
            return

        cls.interest_rate = new_rate

        print("Bank Interest Rate Updated Successfully!")

    # 8. Static Method to Validate Account Number
    @staticmethod
    def validate_account_number(account_number):

        return (
            account_number.isdigit()
            and len(account_number) == 10
        )


# ==========================================
# MAIN PROGRAM - INTERACTIVE CLI MENU
# ==========================================

# Dictionary to manage multiple accounts
accounts = {}

print("\n===== WELCOME TO BANK MANAGEMENT SYSTEM =====")

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Create New Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Account Balance")
    print("6. View Transaction History")
    print("7. Update Bank Interest Rate")
    print("8. Display Total Accounts")
    print("9. Display All Accounts")
    print("10. Exit")

    choice = input("\nEnter your choice: ")

    # 1. Create Account
    if choice == "1":

        name = input("Enter Account Holder Name: ")
        account_number = input("Enter 10-digit Account Number: ")

        if not BankAccount.validate_account_number(account_number):
            print("Invalid Account Number!")
            continue

        if account_number in accounts:
            print("Account Number Already Exists!")
            continue

        try:
            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Initial balance cannot be negative!")
                continue

            account = BankAccount(name, account_number, balance)

            accounts[account_number] = account

            print("Account Created Successfully!")

        except ValueError:
            print("Please enter a valid amount!")

    # 2. Deposit
    elif choice == "2":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            try:
                amount = float(input("Enter Deposit Amount: "))
                accounts[account_number].deposit(amount)

            except ValueError:
                print("Invalid amount!")

        else:
            print("Account Not Found!")

    # 3. Withdraw
    elif choice == "3":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:

            try:
                amount = float(input("Enter Withdrawal Amount: "))
                accounts[account_number].withdraw(amount)

            except ValueError:
                print("Invalid amount!")

        else:
            print("Account Not Found!")

    # 4. Transfer Money
    elif choice == "4":

        sender = input("Enter Sender Account Number: ")
        receiver = input("Enter Receiver Account Number: ")

        if sender in accounts and receiver in accounts:

            try:
                amount = float(input("Enter Transfer Amount: "))

                accounts[sender].transfer(
                    accounts[receiver], amount
                )

            except ValueError:
                print("Invalid amount!")

        else:
            print("Sender or Receiver Account Not Found!")

    # 5. Check Balance
    elif choice == "5":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            accounts[account_number].show_balance()

        else:
            print("Account Not Found!")

    # 6. Transaction History
    elif choice == "6":

        account_number = input("Enter Account Number: ")

        if account_number in accounts:
            accounts[account_number].show_history()

        else:
            print("Account Not Found!")

    # 7. Update Interest Rate
    elif choice == "7":

        try:
            rate = float(input("Enter New Interest Rate (%): "))
            BankAccount.update_interest_rate(rate)

            print("Current Interest Rate:",
                  BankAccount.interest_rate, "%")

        except ValueError:
            print("Invalid interest rate!")

    # 8. Total Accounts
    elif choice == "8":

        print("Total Bank Accounts:",
              BankAccount.total_accounts)

    # 9. Display All Accounts
    elif choice == "9":

        print("\n===== ALL BANK ACCOUNTS =====")

        if len(accounts) == 0:
            print("No accounts available.")

        else:
            for account in accounts.values():
                account.show_balance()
                print("------------------------")

    # 10. Exit
    elif choice == "10":

        print("Thank you for using Bank Management System!")
        break

    else:

        print("Invalid Choice! Please Try Again.")
        continue
