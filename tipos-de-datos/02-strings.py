from functools import reduce


# Ejercicio 12
# Enunciado: Genera una función que, al recibir una frase, devuelva una lista con la longitud de cada palabra. Usa la función map().
def longitudes_palabras(frase):
    # split() separa por espacios y no genera palabras vacías.
    return list(map(len, frase.split()))


# Ejercicio 23
# Enunciado: Concatena una lista de palabras. Usa la función reduce().
def concatenar_palabras(palabras):
    # Valor inicial "": una lista vacía devuelve una cadena vacía.
    return reduce(lambda acumulado, palabra: acumulado + palabra, palabras, "")


# Ejercicio 25
# Enunciado: Crea una función que cuente el número de caracteres en una cadena de texto dada.
def contar_caracteres(cadena):
    # Cuento todos los caracteres, también los espacios.
    return len(cadena)


# Ejercicio 29
# Enunciado: Crea una función que convierta una variable en una cadena de texto y enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
def enmascarar(valor):
    texto = str(valor)
    # Sustituyo por '#' todo salvo los cuatro últimos; si hay cuatro o menos, no enmascaro nada.
    return "#" * max(len(texto) - 4, 0) + texto[-4:]


# Ejercicio 30
# Enunciado: Crea una función que determine si dos palabras son anagramas, es decir, si están formadas por las mismas letras pero en diferente orden.
def son_anagramas(palabra1, palabra2):
    # Comparo en minúsculas para no distinguir mayúsculas.
    primera = palabra1.lower()
    segunda = palabra2.lower()
    # Interpretación: una palabra idéntica a otra no es anagrama, porque el enunciado pide "diferente orden".
    return sorted(primera) == sorted(segunda) and primera != segunda
