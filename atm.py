
'''
class ATM:
    def __init__(self, pin="1234", balance=5000.0):
        self.pin = pin
        self.balance = balance

    def start(self):
        if input("Enter 4-digit PIN: ") != self.pin:
            return print("🔒 Access Denied")
        
        print("✔️ Access Granted")
        while True:
            choice = input("\n1:Balance | 2:Deposit | 3:Withdraw | 4:Exit\nSelect option: ")
            if choice == "1":
                print(f"💵 Balance: ₹{self.balance:.2f}")
            elif choice == "2":
                self.balance += float(input("Enter deposit amount: ₹"))
                print(f"✔️ New Balance: ₹{self.balance:.2f}")
            elif choice == "3":
                amt = float(input("Enter withdrawal amount: ₹"))
                if amt <= self.balance:
                    self.balance -= amt
                    print(f"✔️ Remaining Balance: ₹{self.balance:.2f}")
                else:
                    print("❌ Insufficient funds")
            elif choice == "4":
                print("👋 Goodbye!")
                break

my_atm = ATM()
my_atm.start()
'''
class ATM:
    print("—"*20 + " ATM Machine " + "—"*20)

    def __init__(self, balance, account_number, pin):
        self.balance = balance
        self.account_number = account_number
        self.pin = pin

    def authenticate(self, entered_pin):
        if entered_pin == self.pin:
            print("Authentication Successful. ✅")
            return True
        else:
            print("Authentication Failed. ❌")
            return False

    def choice(self):
        print("\n" + "—"*20 + " ATM Menu " + "—"*20)
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")
        return input("Enter your choice: ")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance:.2f}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"₹{amount:.2f} Deposited Successfully.")
            print(f"New Balance: ₹{self.balance:.2f}")
        else:
            print("Invalid Amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount.")
        elif amount > self.balance:
            print("Insufficient Balance.")
        else:
            self.balance -= amount
            print(f"₹{amount:.2f} Withdrawn Successfully.")
            print(f"New Balance: ₹{self.balance:.2f}")
balance = float(input("Enter Initial Balance: ₹"))
account_number = input("Enter Account Number: ")
pin = int(input("Set a 4-digit PIN: "))

atm = ATM(balance, account_number, pin)
entered_pin = int(input("\nEnter PIN to Login: "))
if atm.authenticate(entered_pin):
    while True:
        ch = atm.choice()

        if ch == "1":
            atm.check_balance()

        elif ch == "2":
            amount = float(input("Enter Deposit Amount: ₹"))
            atm.deposit(amount)

        elif ch == "3":
            amount = float(input("Enter Withdrawal Amount: ₹"))
            atm.withdraw(amount)

        elif ch == "4":
            print("Thank You for Using the ATM. 👋")
            break

        else:
            print("Invalid Choice.")
else:
    print("Access Denied.")