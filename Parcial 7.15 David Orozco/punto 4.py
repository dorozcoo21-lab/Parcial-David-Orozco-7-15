try:
    num1 = int(input("Ingrese primer número entero: "))
    num2 = int(input("Ingrese segundo número entero: "))
    resultado = num1 / num2
    print(f"Resultado: {resultado}")
except ValueError:
    print("Error: Debe ingresar números enteros")
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero")
