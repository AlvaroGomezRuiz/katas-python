from functools import reduce


# Ejercicio 17
# Enunciado: Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().
def digitos_a_numero(digitos):
    # Compruebo cada dígito antes de construir el número.
    for digito in digitos:
        if not isinstance(digito, int) or not 0 <= digito <= 9:
            raise ValueError(f"Dígito no válido: {digito}")
    # Valor inicial 0: una lista vacía devuelve 0 en lugar de error.
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, digitos, 0)


# Ejercicio 21
# Enunciado: Crea una función que calcule el cubo de un número dado mediante una función lambda.
calcular_cubo = lambda numero: numero ** 3


# Ejercicio 26
# Enunciado: Crea una función lambda que calcule el resto de la división entre dos números dados.
calcular_resto = lambda dividendo, divisor: dividendo % divisor
