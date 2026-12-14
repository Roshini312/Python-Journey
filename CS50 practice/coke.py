due=50
print("Amount Due:",due)

while due>0:
    insert = int(input("Insert Coin:"))

    if insert==10 or insert==25 or insert==5:
        due-=insert

    if due>0:
        print("Amount Due:",due)

print("Change Owed:",abs(due))



