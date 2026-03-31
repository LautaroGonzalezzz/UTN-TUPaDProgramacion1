resumen = ""
nombre = input("Ingrese su nombre: ")

while not nombre.isalpha():
    nombre = input("Nombre invalido. Ingrese solo letras: ")

cantidad = input("Cuantos productos va a comprar?: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    cantidad = input("Ingrese un numero entero positivo: ")

cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(cantidad):

    print("\nProducto", i + 1)

    precio = input("Ingrese el precio: ")

    while not precio.isdigit():
        precio = input("Ingrese un numero valido: ")

    precio = int(precio)

    total_sin_descuento += precio

    descuento = input("Tiene descuento? (S/N): ").lower()

    while descuento != "s" and descuento != "n":
        descuento = input("Ingrese S o N: ").lower()

    if descuento == "s":
        precio_con_desc = precio * 0.9
    else:
        precio_con_desc = precio

    total_con_descuento += precio_con_desc
    resumen += f"Producto {i+1}  -  Precio: {precio}  -  Descuento (S/N): {descuento}\n"

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("\n===== RESUMEN =====")
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad}")
print("\n" + resumen)
print(f"Total sin descuentos: {total_sin_descuento}")
print(f"Total con descuentos: {total_con_descuento:.2f}")
print(f"Ahorro total: {ahorro:.2f}")
print(f"Promedio por producto: {promedio:.2f}")