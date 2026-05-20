print("welcome to calculator*****")
list1="""
1.Addition
2.Subtraction
3.Multiplication 
4.Division
5.Modulus   
6.Exponentiation
7.Floor Division
8.Exit  
"""

print(list1)

while True:
    a=eval(input("enter first number:"))
    b=eval(input("enter second number:"))
    choice=int(input("Enter your choice:"))
    if choice==1:
        print("Addition is:",a+b)
    elif choice==2: 
        print("Subtraction is:",a-b)    
    elif choice==3:
        print("Multiplication is:",a*b)
    elif choice==4:
        print("Division is:",a/b)
    elif choice==5:
        print("Modulus is:",a%b)
    elif choice==6:
        print("Exponentiation is:",a**b)
    elif choice==7:
        print("Floor Division is:",a//b)
    elif choice==8:
        exit()
