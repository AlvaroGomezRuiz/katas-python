# Ejercicio 28
# Enunciado: Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    # Interpretación: devuelvo el elemento cuya segunda aparición llega antes. Sin duplicados, devuelvo None.
    return None


# Ejercicio 31
# Enunciado: Crea una función que solicite al usuario ingresar una lista de nombres y luego un nombre para buscar en esa lista. Si el nombre está en la lista, imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una excepción.
def buscar_nombre_en_lista():
    # Interpretación: la lista se introduce separada por comas.
    nombres = [nombre.strip() for nombre in input("Introduce los nombres separados por comas: ").split(",")]
    nombre = input("Nombre a buscar: ").strip()
    for nombre_lista in nombres:
        if nombre_lista == nombre:
            print(f"{nombre} ha sido encontrado en la lista.")
            return nombre
    raise ValueError(f"{nombre} no está en la lista.")


if __name__ == "__main__":
    try:
        buscar_nombre_en_lista()
    except ValueError as error:
        print(error)
