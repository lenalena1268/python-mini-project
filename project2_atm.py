def show_menu():
    print("1.Check Balance")
    print("2.Deposite")
    print("3.Withdraw")
    print("4.Exit")
show_menu()



balance = 5000
def check_balance(balance):
   print("Your balance is : ",balance)

def deposite(balance):
    deposit_amount=int(input("Enter your amount:"))
    balance = balance + deposit_amount
    return balance

def withdraw(balance):
    withdraw_amount=int(input("Enter your amount:"))
    balance = balance - withdraw_amount
    return balance
   
while True:
    choice = int(input("Enter your Choice:"))
    if choice == 1:
        check_balance(balance)
    elif choice == 2:
        balance = deposite(balance)
    elif choice == 3:
        balance = withdraw(balance)
    else:
        print("Exit")
