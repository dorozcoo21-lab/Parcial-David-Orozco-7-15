def calcular_descuento(precio, descuento=10):
    precio_final = precio * (1 - descuento / 100)
    return precio_final

print(" Calculadora de Descuentos ")
total_pagar = 0

for i in range(3):
    precio = float(input(f"Ingrese precio del producto {i+1}: $"))
    total_pagar += calcular_descuento(precio)

print(f"\nTotal a pagar (3 productos con 10% descuento): ${total_pagar:.2f}")
