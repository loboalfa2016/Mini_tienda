name = str(input("enter your name: ")) 
product = str(input("enter the product you want to buy: "))
price = float(input("enter the price of the product: "))
quantity = int(input("enter the quantity you want to buy: ")) 

total = price * quantity 

if total >= 50000:
    discount = total * 0.05
    total -= discount
    print(f"Congratulations {name}! You have received a 10% discount.") 
    print(f"The total price for {quantity} {product}(s) is: ${total:.2f}")
else:
    print(f"The total price for {quantity} {product}(s) is: ${total:.2f}")
print("Thank you for shopping with us!")
print(f"your name is {name} ")
print(f"your product is {product} and the quantity is {quantity}")
print(f"the price of the product is {price}")
print(f"the discount is {discount:.2f}")
print(f"the total price is {total:.2f}")


