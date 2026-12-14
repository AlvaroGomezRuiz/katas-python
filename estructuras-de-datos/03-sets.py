# Ejercicio 13
# Enunciado: Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().
def mayusculas_y_minusculas(caracteres):
    # set() elimina los repetidos; paso antes a minúsculas para que "a" y "A" cuenten como una letra.
    letras_unicas = sorted(set(map(str.lower, caracteres)))
    # Ordeno para que el resultado no dependa del orden interno del set.
    return list(map(lambda letra: (letra.upper(), letra), letras_unicas))
