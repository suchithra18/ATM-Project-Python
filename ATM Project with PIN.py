class BankAccount:
    def __init__(self,name,pin,balance=0):
        self.name=name
        self.pin=pin
        self.balance=balance
        
    def check_balance(self):
        print(f"\nCurrent Balance:  ₹{self.balance}")

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"\n₹{amount} deposited successfully.")
        else:
            print("\nInvalid deposit amount.")

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"\n₹{amount} withdrawn successfully.")
        else:
            print("\nInsufficient balance.")

#---Main Program---
name=input("Enter account holder name: ")
pin=input("Set your 4-digit PIN: ")
account=BankAccount(name,pin)

#---PIN Varification ---
attempts=3
while attempts>0:
    entered_pin=input("Enter your PIN: ")
    if entered_pin==account.pin:
        print("\nPIN verified successfully!")
        break
    else:
        attempts-=1
        print(f"Wrong PIN! Attempts left: {attempts}")

if attempts==0:
    print("\nToo many wrong attempts. ATM blocked!")
    exit()

#---ATM Menu---
while True:
    print("\n----ATM MENU----")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        account.check_balance()
    elif choice==2:
        amount=float(input("Enter deposit amount: "))
        account.deposit(amount)
    elif choice==3:
        amount=float(input("Enter withdrawal amount: "))
        account.withdraw(amount)
    elif choice==4:
        print("\nThank you for using ATM!")
        break
    else:
        print("\nInvalid choice. Please try again.")
               



































            
            
        
