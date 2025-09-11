#exercise -2 shopping cart program

item=input("what item would you like to buy :")
quantity=int(input("how many items would you like to buy :"))
price=float(input("whats the price :"))

total=price*quantity
print(f"you have bought {quantity} x{item}'s")
print(f"your total is: {total}")