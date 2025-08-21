class BankAccount:
    def __init__(self,account_number,balance):
        self.__account_number=account_number
        self.__balance=balance
    def deposit(self,amount):
        self.__balance=self.__balance+amount
        print("Deposited successfully")
    def withdraw(self,amount):
        if self.__balance>amount:
            self.__balance=self.__balance-amount
            print("Withdrawn successfully")
        else:
            print("Not enough balance")
    def show_details(self):
        print("Account number:",self.__account_number)
        print("Balance:",self.__balance)
v=BankAccount(521730,1000)
v.show_details()
amt=int(input("Enter the amount you want to deposit: "))
v.deposit(amt)
v.show_details()
amt=int(input("Enter the amount you want to withdraw: "))
v.withdraw(amt)
v.show_details()
