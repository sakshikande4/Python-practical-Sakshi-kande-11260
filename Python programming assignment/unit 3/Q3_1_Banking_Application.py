class BankAccount:

    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, name, account_number, balance=0):

        self.name = name
        self._account_number = account_number
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    # Static Method
    @staticmethod
    def validate_account(number):
        return number.isdigit() and len(number) == 10

    # Deposit
    def deposit(self, amount):

        if amount <= 0:
            print("Invalid deposit amount.")
            return

        self.__balance += amount
        self.history.append(f"Deposited: Rs.{amount}")

        print("Amount deposited successfully.")

    # Withdraw
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid withdrawal amount.")

        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")

        else:
            self.__balance -= amount
            self.history.append(f"Withdrawn: Rs.{amount}")

            print("Withdrawal successful.")

    # Transfer
    def transfer(self, other, amount):

        if amount <= 0:
            print("Invalid transfer amount.")

        elif amount > self.__balance:
            print("Insufficient balance.")

        else:
            self.__balance -= amount
            other.__balance += amount

            self.history.append(
                f"Transferred Rs.{amount} to {other.name}"
            )

            other.history.append(
                f"Received Rs.{amount} from {self.name}"
            )

            print("Transfer successful.")

    # Display Balance
    def show_balance(self):
        print("Current Balance: Rs.", self.__balance)

    # Display History
    def show_history(self):

        print("\nTransaction History:")

        for transaction in self.history:
            print(transaction)

    # Class Method
    @classmethod
    def update_interest_rate(cls, rate):

        cls.interest_rate = rate
        print("Interest rate updated successfully.")

    @classmethod
    def show_total_accounts(cls):

        print("Total Accounts:", cls.total_accounts)


# Main Program

accounts = {}

while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Show Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        name = input("Enter customer name: ")
        number = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account(number):
            print("Invalid account number.")
            continue

        if number in accounts:
            print("Account already exists.")
            continue

        balance = float(input("Enter initial balance: "))

        if balance < 0:
            print("Balance cannot be negative.")
            continue

        accounts[number] = BankAccount(
            name, number, balance
        )

        print("Account created successfully.")

    elif choice == "2":

        number = input("Enter account number: ")

        if number in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[number].deposit(amount)
        else:
            print("Account not found.")

    elif choice == "3":

        number = input("Enter account number: ")

        if number in accounts:
            amount = float(input("Enter withdrawal amount: "))
            accounts[number].withdraw(amount)
        else:
            print("Account not found.")

    elif choice == "4":

        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:

            amount = float(input("Enter transfer amount: "))

            accounts[sender].transfer(
                accounts[receiver], amount
            )

        else:
            print("Invalid account details.")

    elif choice == "5":

        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].show_balance()
        else:
            print("Account not found.")

    elif choice == "6":

        number = input("Enter account number: ")

        if number in accounts:
            accounts[number].show_history()
        else:
            print("Account not found.")

    elif choice == "7":

        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest_rate(rate)

    elif choice == "8":

        BankAccount.show_total_accounts()

    elif choice == "9":

        print("Thank you for using our banking system.")
        break

    else:
        print("Invalid choice.")