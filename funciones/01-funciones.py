# Ejercicio 5
# Enunciado: Escribe una función que tome una lista de números como parámetro y un valor opcional nota_aprobado (por defecto 5). La función debe calcular la media de los números en la lista y determinar si la media es mayor o igual que nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario, "suspenso". La función debe devolver una tupla que contenga la media y el estado.
def media_y_estado(numeros, nota_aprobado=5):
    if not numeros:
        raise ValueError("La lista no puede estar vacía")
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


# Ejercicio 6
# Enunciado: Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("El factorial solo se define para enteros")
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    # Caso base: 0! y 1! valen 1 y detienen la recursión.
    if n <= 1:
        return 1
    # Caso recursivo: n! = n * (n - 1)!
    return n * factorial(n - 1)


# Ejercicio 10
# Enunciado: Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
class ListaVaciaError(Exception):
    """Error propio para calcular un promedio sin datos."""


def calcular_promedio_validado(numeros):
    if not numeros:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía")
    return sum(numeros) / len(numeros)


def mostrar_promedio(numeros):
    # Manejo el error aquí, donde se decide qué mostrar al usuario.
    try:
        print(f"Promedio: {calcular_promedio_validado(numeros)}")
    except ListaVaciaError as error:
        print(f"Error: {error}")


# Ejercicio 27
# Enunciado: Crea una función que calcule el promedio de una lista de números.
def calcular_promedio(numeros):
    if not numeros:
        raise ValueError("La lista no puede estar vacía")
    return sum(numeros) / len(numeros)


# Ejercicio 36
# Enunciado: Crea una función llamada procesar_texto. Procesa un texto según la opción especificada: contar_palabras, reemplazar_palabras o eliminar_palabra. Crear una función contar_palabras que cuente el número de veces que aparece cada palabra en el texto y devuelva un diccionario. Crear una función reemplazar_palabras para sustituir una palabra_original por una palabra_nueva en el texto y devolver el texto modificado. Crear una función eliminar_palabra que elimine una palabra del texto y devuelva el texto sin ella. Crear la función procesar_texto que reciba un texto, una opción ("contar", "reemplazar", "eliminar") y un número variable de argumentos según la opción elegida. Caso de uso: Verificar el funcionamiento completo de procesar_texto.
def contar_palabras(texto):
    conteo = {}
    # Interpretación: palabra es lo que queda entre espacios; no normalizo signos ni mayúsculas.
    for palabra in texto.split():
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    # Reemplazo palabras completas, no fragmentos: "gato" no cambia dentro de "gatos".
    # split/join unifica los espacios del texto resultante.
    return " ".join(palabra_nueva if palabra == palabra_original else palabra for palabra in texto.split())


def eliminar_palabra(texto, palabra):
    return " ".join(palabra_texto for palabra_texto in texto.split() if palabra_texto != palabra)


def procesar_texto(texto, opcion, *args):
    # *args recoge los argumentos extra; cada función comprueba que recibe exactamente los suyos.
    if opcion == "contar":
        return contar_palabras(texto, *args)
    if opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    if opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    raise ValueError(f"Opción no válida: {opcion}")


if __name__ == "__main__":
    # Caso de uso del ejercicio 36. El texto de ejemplo lo creo yo; el enunciado no aporta ninguno.
    texto = "el gato come y el perro come"
    print(procesar_texto(texto, "contar"))
    print(procesar_texto(texto, "reemplazar", "gato", "gata"))
    print(procesar_texto(texto, "eliminar", "el"))
    mostrar_promedio([])
    mostrar_promedio([4, 6, 8])
