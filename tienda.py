name = str(input("enter your name: ")) 
product = str(input("enter the product you want to buy: "))
price = float(input("enter the price of the product: "))
quantity = int(input("enter the quantity you want to buy: ")) 

# 1. Subtotal
subtotal = price * quantity

# 2. Descuento
discount = 0
if subtotal >= 50000:
    discount = subtotal * 0.05
    print(f"Congratulations {name}! You have received a 5% discount.") 

# 3. Subtotal con descuento
subtotal_with_discount = subtotal - discount

# 4. IVA (19%)
iva = subtotal_with_discount * 0.19

# 5. Total final
total_final = subtotal_with_discount + iva

print("Thank you for shopping with us!")
print(f"Your name is {name} ")
print(f"Your product is {product} and the quantity is {quantity}")
print(f"The price of the product is ${price:.2f}")
print(f"\nDesglose de la compra:")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Descuento: -${discount:.2f}")
print(f"Subtotal con descuento: ${subtotal_with_discount:.2f}")
print(f"IVA (19%): ${iva:.2f}")
print(f"Total final: ${total_final:.2f}")


