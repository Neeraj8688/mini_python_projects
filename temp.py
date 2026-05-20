house=[]
for i in range(2):
    row=[]
    for j in range(2):
        res=int(input(f"ENTER THE DAY {j+1} ELECTRICITY CONSUMPTION OF HOUSE{i+1} : "))
        row.append(res)
        house.append(row)
print(house)