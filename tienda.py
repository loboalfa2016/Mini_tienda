name = str(input("Ingrese su nombre: "))
client_type = int(input("Tipo de cliente (1=Regular, 2=VIP): "))
product = str(input("Ingrese el producto que desea comprar: "))
price = float(input("Ingrese el precio del producto: "))
quantity = int(input("Ingrese la cantidad que desea comprar: "))

# validaciones
error = False
if not name.strip():
    print("Nombre obligatorio")
    error = True
if client_type not in (1, 2):
    print("Tipo de cliente inválido")
    error = True
if price <= 0:
    print("Precio inválido")
    error = True
if quantity <= 0:
    print("Cantidad inválida")
    error = True

# si hay error, terminamos para evitar cálculos posteriores
if error:
    # podemos salir inmediatamente
    import sys
    sys.exit(1)





# 1. Subtotal
subtotal = price * quantity

# Determinar tipo de cliente legible
if client_type == 1:
    cliente_str = "Regular"
elif client_type == 2:
    cliente_str = "VIP"
else:
    cliente_str = "Desconocido"

# 2. Descuento según reglas:
# - Regular -> 5%
# - VIP -> 10%
# - VIP y subtotal > 200000 -> 15%
discount_rate = 0.0
if client_type == 1:
    discount_rate = 0.05
elif client_type == 2:
    discount_rate = 0.10
    if subtotal > 200000:
        discount_rate = 0.15

discount = subtotal * discount_rate

# 3. Subtotal con descuento
subtotal_with_discount = subtotal - discount

# 4. IVA (19%)
iva = subtotal_with_discount * 0.19

# 5. Total final
total_final = subtotal_with_discount + iva

# Clasificación de compra según total final
if total_final < 50000:
    clasificacion = "Compra pequeña"
elif total_final < 150000:
    clasificacion = "Compra mediana"
else:
    clasificacion = "Compra grande"

print("Gracias por comprar con nosotros!")
print(f"Nombre: {name}")
print(f"Tipo de cliente: {cliente_str}")
print(f"Producto: {product} | Cantidad: {quantity}")
print(f"Precio unitario: ${price:.2f}")
print("\nDesglose de la compra:")
print(f"1. Subtotal: ${subtotal:.2f}")
print(f"2. Descuento: -${discount:.2f}")
print(f"3. Subtotal con descuento: ${subtotal_with_discount:.2f}")
print(f"4. IVA (19%): ${iva:.2f}")
print(f"5. Total final: ${total_final:.2f}")

# Mensaje final obligatorio
print(f"\nGracias por tu compra, {name}.")
print(f"Eres cliente {cliente_str}.")
print(f"Tipo de compra: {clasificacion}.")


