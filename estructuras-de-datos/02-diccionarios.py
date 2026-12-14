# Ejercicio 1
# Enunciado: Escribe una función que reciba una cadena de texto como parámetro y devuelva un diccionario con las frecuencias de cada letra en la cadena. Los espacios no deben ser considerados.
def frecuencias_letras(cadena):
    frecuencias = {}
    # Paso a minúsculas: "A" y "a" cuentan como la misma letra.
    for caracter in cadena.lower():
        if caracter == " ":
            continue
        frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias


# Ejercicio 18
# Enunciado: Escribe un programa en Python que cree una lista de diccionarios con información de estudiantes (nombre, edad, calificación) y use filter para extraer a los estudiantes con una calificación mayor o igual a 90.
def estudiantes_destacados(estudiantes):
    return list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes))


# Ejercicio 32
# Enunciado: Crea una función que tome un nombre completo y una lista de empleados, busque el nombre en la lista y devuelva el puesto del empleado si se encuentra; de lo contrario, devuelve un mensaje indicando que la persona no trabaja aquí.
def buscar_puesto(nombre_completo, empleados):
    # Interpretación: cada empleado es un diccionario con las claves "nombre" y "puesto".
    for empleado in empleados:
        if empleado["nombre"] == nombre_completo.strip():
            return empleado["puesto"]
    return f"{nombre_completo} no trabaja aquí."


if __name__ == "__main__":
    # Datos de ejemplo creados para el programa del ejercicio 18.
    estudiantes = [
        {"nombre": "Ana", "edad": 20, "calificacion": 95},
        {"nombre": "Luis", "edad": 22, "calificacion": 78},
        {"nombre": "Marta", "edad": 21, "calificacion": 90},
    ]
    for estudiante in estudiantes_destacados(estudiantes):
        print(f"{estudiante['nombre']} tiene una calificación de {estudiante['calificacion']}.")
