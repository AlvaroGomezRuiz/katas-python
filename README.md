# Proyecto 3: Katas Python

## Requisitos y ejecución

- Python 3.10 o superior (compilado con 3.10.11 y 3.13.9). No necesita dependencias externas.
- Cada archivo se ejecuta con `python <ruta>`, desde la carpeta de la entrega (por ejemplo, `python tipos-de-datos/01-numeros.py`) o desde otra carpeta con la ruta completa. Los programas interactivos piden los datos por teclado.
- `condicionales/01-condicionales.py` ejecuta sus cinco programas en orden.

## Estructura

| Bloque | Contenido |
|---|---|
| `tipos-de-datos/` | Números (17, 21, 26) y cadenas (12, 23, 25, 29, 30) |
| `estructuras-de-datos/` | Listas (2, 3, 4, 7, 9, 14, 15, 16, 19, 20, 22, 24, 33), diccionarios (1, 18, 32) y sets (13) |
| `condicionales/` | Control de errores y decisiones (8, 11, 37, 38, 39, 40) |
| `iteracion/` | Bucles (28, 31) |
| `funciones/` | Funciones, recursividad, excepciones propias y `*args` (5, 6, 10, 27, 36) |
| `clases-oop/` | Clases `Arbol` y `UsuarioBanco` (34, 35) |

Cada ejercicio tiene en su cabecera el enunciado y su número.

## Pasos seguidos

1. Lectura del enunciado y de las diapositivas del temario sobre condicionales, bucles, excepciones, funciones, `map`, `filter`, `reduce`, `lambda`, clases y módulos.
2. Plan previo con los 40 ejercicios, su clasificación por temas y las técnicas exigidas en cada uno. Las ambigüedades del enunciado se resolvieron según la sección "Interpretaciones".
3. Implementación por bloques temáticos, con el enunciado en la cabecera de cada ejercicio.
4. Pruebas automáticas de cada bloque (casos normales, límites y errores) y comprobación de que detectan errores introducidos a propósito. Las pruebas no forman parte de esta entrega.
5. Ejecución de los programas interactivos (ejercicios 8, 11, 31, 37, 38 y 40) con entradas válidas e inválidas, y de los casos de uso de los ejercicios 34, 35 y 36.

## Interpretaciones

Donde el enunciado admite más de una lectura, elegí la siguiente:

- **Ej. 3:** "contener" significa que la palabra objetivo aparece dentro de la palabra de la lista.
- **Ej. 7:** cada tupla se convierte en una cadena con sus elementos separados por espacios.
- **Ej. 9:** la comparación con las mascotas prohibidas distingue mayúsculas.
- **Ej. 1, 14, 13:** no distingo mayúsculas al contar letras, buscar inicios o formar pares de letras.
- **Ej. 1:** los espacios no se cuentan. El resto de caracteres sí.
- **Ej. 16 y 36:** una palabra es el texto entre espacios. Los signos de puntuación forman parte de la palabra.
- **Ej. 24:** la diferencia total es el primer valor menos los siguientes, en orden.
- **Ej. 28:** el primer duplicado es el elemento cuya segunda aparición llega antes. Si no hay duplicados, devuelve `None`.
- **Ej. 30:** dos palabras idénticas no son anagramas, porque el enunciado pide "diferente orden".
- **Ej. 31:** la lista de nombres se introduce separada por comas. Si el nombre no está, se lanza `ValueError`.
- **Ej. 32:** cada empleado es un diccionario con las claves `nombre` y `puesto`.
- **Ej. 34:** `quitar_rama` usa índices desde 0, como las listas de Python.
- **Ej. 35:** la cuenta corriente se guarda como dato y no cambia las reglas de saldo. En `transferir_dinero`, el dinero sale del usuario que se pasa como argumento. En el caso de uso, Bob tiene 70 y no puede transferir 80, así que la operación se rechaza y se muestra el error.
- **Ej. 37:** franjas: día de 6 a 13, tarde de 14 a 20 y noche de 21 a 5.
- **Ej. 38:** los cortes usan `<`, así que 69.5 es insuficiente.
- **Ej. 40:** el cupón es un importe fijo en euros. El precio final nunca es negativo.

## Declaración de uso de IA


Durante el proyecto utilicé herramientas de inteligencia artificial (Chat-GPT 6.2 High), como apoyo para comprender conceptos de Python, desarrollar soluciones, resolver dudas y revisar el código. Todo el codigo lo pique a mano, no he hecho copia y pega, solamente es mi tutor personal privado.
