"""market product purchasing"""
lists="""
Rice    RS 10/kg
Sugar   RS 8/kg
Oil     Rs 35/litre
Salt    RS 25/kg
Paneer  RS 40/kg
Maggie  RS 12/pack
Boost   RS 200/kg

"""
price=0
pricelist=[]
total_price=0
final_price=0
qlist=[]
plist=[]
#items
items={
    "rice":10,
    "sugar":8,
    "oil":35,
    "salt":25,
    "panner":40,
    "maggie":12,
    "boost":200

}
while True:
    option=int(input("For Shopping:\n1.list of items and 2.Exit:"))
    if option==2:
        print("Thanks for Shopping Come Again")
        break 
    elif option==1:
        print(lists)
        while True:
            option1=int(input("Press 1 For item and 2 For Close:"))
            if option1==1:
                ip1=input("Enter the item to buy:").lower()
                while True:
                    quan=input("Enter quantity:")
                    if quan.isdigit():
                        quantity=int(quan)
                        break
                    else:
                        print("please enter the valid quantity")
                if ip1 in items:
                    price=quantity * items[ip1]
                    plist.append(ip1)
                    qlist.append(quantity)
                    while True:
                        total_price+=price
                        pricelist.append(price)
                        print(total_price)
                        break
            elif option1==2:
                print("*"*40) 
                print("YOUR BILL AMMOUNT")
                print("*"*40)
                print(f"Your products:\tQuantity:\tAmounts:")
                for i in range(len(plist)):
                    print(f"{plist[i]}\t\t{qlist[i]}\t\t{pricelist[i]}")
                print("*"*40)
                print(f"Total Bill:{total_price}\t\tDiscount:18%")
                discount=total_price*0.18
                print("Discount:",discount)
                print(f"Final Ammount:{total_price-discount}")
                print("*"*40)
                print("**Thank You For Shopping--Visit Again**")
                print("*"*40)
                break
        break

