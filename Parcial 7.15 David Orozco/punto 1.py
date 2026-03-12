n = int(input("Ingrese un número entero positivo: "))

print(f"Números primos menores o iguales a {n}:")
contador_primos = 0

for num in range(2, n + 1):
    es_primo = True
    
    for i in range(2, num):
        if num % i == 0:
            es_primo = False
            break
    
    if es_primo:
        print(num, end=" ")
        contador_primos += 1

print(f"\nSe encontraron {contador_primos} números primos.")
