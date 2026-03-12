def analizar_texto(*args, **kwargs):
    texto = " ".join(args)
    vocales = 'aeiouAEIOU'
    
    if kwargs.get('contar_vocales', False):
        print(f"Total de vocales: {sum(texto.count(v) for v in vocales)}")
    
    if kwargs.get('contar_palabras', False):
        print(f"Total de palabras: {len(texto.split())}")

analizar_texto("Maybellin es la mejor", "La mejor profesora", contar_vocales=True, contar_palabras=True)

