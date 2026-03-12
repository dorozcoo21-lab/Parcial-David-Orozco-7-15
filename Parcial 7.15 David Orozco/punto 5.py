estudiantes = []
while True:
    nombre = input("Nombre: ")
    if nombre.lower() == 'fin': break
    nota = float(input(f"Nota {nombre}: "))
    estudiantes.append({"nombre": nombre, "nota": nota})
    
    print(f"Estudiantes hasta ahora: {len(estudiantes)}")
    print(f"Promedio: {sum(x['nota'] for x in estudiantes)/len(estudiantes):.2f}")
    print(f"Mejor: {max(estudiantes, key=lambda x: x['nota'])['nombre']}: {max(estudiantes, key=lambda x: x['nota'])['nota']}")
    print(f"Peor: {min(estudiantes, key=lambda x: x['nota'])['nombre']}: {min(estudiantes, key=lambda x: x['nota'])['nota']}")
    print("-" * 30)

