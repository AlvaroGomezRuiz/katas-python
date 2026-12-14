from functools import reduce


# Ejercicio 2
# Enunciado: Dada una lista de números, obtén una nueva lista con el doble de cada valor. Usa la función map().
def duplicar_valores(numeros):
    return list(map(lambda numero: numero * 2, numeros))


# Ejercicio 3
# Enunciado: Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
def palabras_que_contienen(palabras, palabra_objetivo):
    # Interpretación: "contener" significa que la palabra objetivo aparece dentro de la palabra ('gat' está en 'gatito').
    return [palabra for palabra in palabras if palabra_objetivo in palabra]


# Ejercicio 4
# Enunciado: Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().
def diferencia_listas(lista_a, lista_b):
    # map se detiene en la lista más corta sin avisar, así que compruebo antes la longitud.
    if len(lista_a) != len(lista_b):
        raise ValueError("Las listas deben tener la misma longitud")
    return list(map(lambda a, b: a - b, lista_a, lista_b))


# Ejercicio 7
# Enunciado: Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().
def tuplas_a_strings(tuplas):
    # Interpretación: cada tupla se convierte en una cadena con sus elementos separados por espacios.
    return list(map(lambda tupla: " ".join(map(str, tupla)), tuplas))


# Ejercicio 9
# Enunciado: Escribe una función que tome una lista de nombres de mascotas como parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().
MASCOTAS_PROHIBIDAS = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]


def excluir_mascotas_prohibidas(mascotas):
    # Comparación exacta: distingue mayúsculas, tal como están escritos los nombres del enunciado.
    return list(filter(lambda mascota: mascota not in MASCOTAS_PROHIBIDAS, mascotas))


# Ejercicio 14
# Enunciado: Crea una función que retorne las palabras de una lista que comiencen con una letra en específico. Usa la función filter().
def palabras_que_empiezan_por(palabras, letra):
    # Interpretación: no distingo mayúsculas, así que "a" y "A" son la misma letra.
    return list(filter(lambda palabra: palabra.lower().startswith(letra.lower()), palabras))


# Ejercicio 15
# Enunciado: Crea una función lambda que sume 3 a cada número de una lista dada.
def sumar_tres_a_lista(numeros):
    sumar_tres = lambda numero: numero + 3
    # La lambda se aplica a cada elemento con map.
    return list(map(sumar_tres, numeros))


# Ejercicio 16
# Enunciado: Escribe una función que tome una cadena de texto y un número entero n como parámetros y devuelva una lista de todas las palabras que sean más largas que n. Usa la función filter().
def palabras_mas_largas_que(texto, n):
    # Un signo de puntuación pegado a una palabra cuenta como carácter.
    return list(filter(lambda palabra: len(palabra) > n, texto.split()))


# Ejercicio 19
# Enunciado: Crea una función lambda que filtre los números impares de una lista dada.
def filtrar_impares(numeros):
    es_impar = lambda numero: numero % 2 != 0
    return list(filter(es_impar, numeros))


# Ejercicio 20
# Enunciado: Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().
def solo_enteros(elementos):
    # Excluyo bool: en Python, True es un int, pero no es un número a conservar.
    return list(filter(lambda elemento: isinstance(elemento, int) and not isinstance(elemento, bool), elementos))


# Ejercicio 22
# Enunciado: Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
def producto_total(numeros):
    # Valor inicial 1: el producto de una lista vacía es 1.
    return reduce(lambda acumulado, numero: acumulado * numero, numeros, 1)


# Ejercicio 24
# Enunciado: Calcula la diferencia total en los valores de una lista. Usa la función reduce().
def diferencia_total(numeros):
    if not numeros:
        raise ValueError("La lista está vacía")
    # Interpretación: al primer valor se le restan los demás, en orden.
    return reduce(lambda acumulado, numero: acumulado - numero, numeros)


# Ejercicio 33
# Enunciado: Crea una función lambda que sume elementos correspondientes de dos listas dadas.
def sumar_listas(lista_a, lista_b):
    # Compruebo la longitud porque map se detiene en la lista más corta sin avisar.
    if len(lista_a) != len(lista_b):
        raise ValueError("Las listas deben tener la misma longitud")
    suma = lambda a, b: a + b
    return list(map(suma, lista_a, lista_b))
