#by using functions
balance=0
def display_choices():
    list1="""
ATM SYSTEM*****
1.CREDIT
2.DEBIT
3.BALANCE
4.EXIT
"""
    print(list1)

def credit():
    global balance
    amt=int(input("Enter ammount:"))
    balance+=amt
    print(f"{amt}Rs credited successfully")
def debit():
    global balance
    amt1=int(input("Enter ammount:"))
    balance-=amt1
    print(f"{amt1}Rs debited successfully")
def balance_check():
    global balance
    print(f"Balance:{balance}")
display_choices()
while True:
    choice=int(input("enter the choices (1-4) :"))
    if choice==1:
        credit()
    elif choice==2:
        debit()
    elif choice==3:
        balance_check()
    elif choice==4:
        print("Thank You Visit Again")
        break
    else:
        print("please enter the valid choice")
        break


    
