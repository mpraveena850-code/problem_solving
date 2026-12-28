n = int(input())

total = 0

for i in range(n):
    item, quantity = input().split()
    quantity = int(quantity)

    if item == "M":
        price = 500
    elif item == "J":
        price = 3000
    elif item == "T":
        price = 1500
    elif item == "P":
        price = 10

    amount = price * quantity
    total = total + amount

print(total, "total")
