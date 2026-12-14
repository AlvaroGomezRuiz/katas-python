import math


# Ejercicio 8
# Enunciado: Escribe un programa en Python que pida al usuario dos números e intente dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja esas excepciones de manera adecuada y muestra un mensaje indicando si la división fue exitosa o no.
def dividir_numeros(texto_numerador, texto_divisor):
    # float() lanza ValueError si el texto no es numérico; dividir entre cero lanza ZeroDivisionError.
    return float(texto_numerador) / float(texto_divisor)


def programa_division():
    try:
        primero = input("Primer número: ")
        segundo = input("Segundo número: ")
        resultado = dividir_numeros(primero, segundo)
        print(f"División exitosa: {primero} / {segundo} = {resultado}")
    except ValueError:
        print("La división no se pudo realizar: hay un valor no numérico.")
    except ZeroDivisionError:
        print("La división no se pudo realizar: no se puede dividir por cero.")


# Ejercicio 11
# Enunciado: Escribe un programa que pida al usuario que introduzca su edad. Si el usuario ingresa un valor no numérico o un valor fuera del rango esperado (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
def validar_edad(texto):
    try:
        edad = int(texto)
    except ValueError:
        # Cambio el mensaje técnico de int() por uno comprensible para el usuario.
        raise ValueError("debe ser un número entero") from None
    if edad < 0 or edad > 120:
        raise ValueError("debe estar entre 0 y 120")
    return edad


def programa_edad():
    try:
        edad = validar_edad(input("Introduce tu edad: "))
        print(f"Edad válida: {edad} años.")
    except ValueError as error:
        print(f"Edad no válida: {error}.")


# Ejercicio 37
# Enunciado: Genera un programa que nos indique si es de noche, de día o de tarde según la hora proporcionada por el usuario.
def momento_del_dia(hora):
    if not isinstance(hora, int) or not 0 <= hora <= 23:
        raise ValueError("La hora debe ser un entero entre 0 y 23")
    # Franjas elegidas: día 6-13, tarde 14-20 y noche 21-5. La noche cruza la medianoche.
    if 6 <= hora <= 13:
        return "día"
    elif 14 <= hora <= 20:
        return "tarde"
    else:
        return "noche"


def programa_momento_del_dia():
    try:
        hora = int(input("Introduce la hora (0 a 23): "))
        print(f"Es de {momento_del_dia(hora)}.")
    except ValueError:
        print("Hora no válida: introduce un número entero entre 0 y 23.")


# Ejercicio 38
# Enunciado: Escribe un programa que determine qué calificación en texto tiene un alumno según su calificación numérica. Reglas: 0 - 69: insuficiente 70 - 79: bien 80 - 89: muy bien 90 - 100: excelente
def calificacion_texto(nota):
    if nota < 0 or nota > 100:
        raise ValueError("La calificación debe estar entre 0 y 100")
    # Uso "<" en cada corte: 69.5 queda en insuficiente y no en un hueco sin categoría.
    if nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    return "excelente"


def programa_calificacion():
    try:
        nota = float(input("Calificación numérica (0 a 100): "))
        print(f"Calificación: {calificacion_texto(nota)}.")
    except ValueError:
        print("Calificación no válida: introduce un número entre 0 y 100.")


# Ejercicio 39
# Enunciado: Escribe una función que tome dos parámetros: figura (una cadena que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos necesarios para calcular el área de la figura).
def area_figura(figura, datos):
    if figura not in ("rectangulo", "circulo", "triangulo"):
        raise ValueError(f"Figura no válida: {figura}")
    if any(medida <= 0 for medida in datos):
        raise ValueError("Las medidas deben ser mayores que cero")
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    if figura == "triangulo":
        base, altura = datos
        return base * altura / 2
    (radio,) = datos
    return math.pi * radio ** 2


# Ejercicio 40
# Enunciado: Escribe un programa en Python que utilice condicionales para determinar el monto final de una compra en una tienda en línea, después de aplicar un descuento. El programa debe: a. Solicitar al usuario el precio original de un artículo. b. Preguntar si tiene un cupón de descuento (respuesta sí o no). c. Si la respuesta es sí, solicitar el valor del cupón de descuento. d. Aplicar el descuento al precio original, siempre que el valor del cupón sea válido (mayor a cero). e. Mostrar el precio final de la compra, considerando o no el descuento. f. Usar estructuras de control de flujo (if, elif, else) para llevar a cabo las acciones.
def calcular_precio_final(precio_original, valor_cupon=None):
    if precio_original < 0:
        raise ValueError("El precio no puede ser negativo")
    # Sin cupón, o con un cupón que no es mayor que cero, no hay descuento.
    if valor_cupon is None or valor_cupon <= 0:
        return precio_original
    # Interpretación: el cupón es un importe fijo en euros. max(..., 0) evita importes negativos.
    return round(max(precio_original - valor_cupon, 0), 2)


def programa_descuento():
    try:
        precio_original = float(input("Precio original del artículo: "))
        respuesta = input("¿Tienes cupón de descuento? (sí/no): ").strip().lower()
        if respuesta in ("sí", "si"):
            valor_cupon = float(input("Valor del cupón: "))
            if valor_cupon <= 0:
                print("El valor del cupón no es válido: no se aplica descuento.")
        elif respuesta == "no":
            valor_cupon = None
        else:
            print("Respuesta no válida: responde sí o no.")
            return
        precio_final = calcular_precio_final(precio_original, valor_cupon)
        print(f"Precio final: {precio_final:.2f} €")
    except ValueError:
        print("Valor no válido: introduce números y un precio que no sea negativo.")


if __name__ == "__main__":
    # Ejecuto los cinco programas en orden; cada uno pide sus datos por teclado.
    programa_division()
    programa_edad()
    programa_momento_del_dia()
    programa_calificacion()
    programa_descuento()
