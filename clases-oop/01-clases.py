# Ejercicio 34
# Enunciado: Crea la clase Arbol. Define un árbol genérico con un tronco y ramas como atributos. Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol. Código a seguir: Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes. Implementar el método quitar_rama para eliminar una rama en una posición específica. Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes. Caso de uso: a. Crear un árbol. b. Hacer crecer el tronco una unidad. c. Añadir una nueva rama. d. Hacer crecer todas las ramas una unidad. e. Añadir dos nuevas ramas. f. Retirar la rama situada en la posición 2. g. Obtener información sobre el árbol.
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [longitud + 1 for longitud in self.ramas]

    def quitar_rama(self, posicion):
        # Índices desde 0 como en Python. Rechazo negativos: list.pop(-1) quitaría la última rama sin avisar.
        if not 0 <= posicion < len(self.ramas):
            raise IndexError(f"No hay ninguna rama en la posición {posicion}")
        self.ramas.pop(posicion)

    def info_arbol(self):
        # Devuelvo una copia de la lista para que quien llama no modifique el árbol.
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": list(self.ramas),
        }


# Ejercicio 35
# Enunciado: Crea la clase UsuarioBanco. Representa a un usuario de un banco con su nombre, saldo y si tiene o no cuenta corriente. Métodos: retirar_dinero, transferir_dinero, agregar_dinero. Código a seguir: Inicializar un usuario con nombre, saldo y un indicador (True o False) de cuenta corriente. Implementar retirar_dinero para sustraer dinero del saldo, lanzando un error si no es posible. Implementar transferir_dinero para transferir dinero desde otro usuario, lanzando un error en caso de fallo. Implementar agregar_dinero para aumentar el saldo del usuario. Caso de uso: a. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo inicial de 50, ambos con cuenta corriente. b. Agregar 20 unidades al saldo de Bob. c. Transferir 80 unidades de Bob a Alicia. d. Retirar 50 unidades del saldo de Alicia.
class SaldoInsuficienteError(Exception):
    """Error propio para operaciones que superan el saldo disponible."""


class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        # Interpretación: la cuenta corriente se guarda como dato y no cambia las reglas de saldo.
        self.cuenta_corriente = cuenta_corriente

    def _validar_cantidad(self, cantidad):
        if isinstance(cantidad, bool) or not isinstance(cantidad, (int, float)) or cantidad <= 0:
            raise ValueError("La cantidad debe ser un número mayor que cero")

    def agregar_dinero(self, cantidad):
        self._validar_cantidad(cantidad)
        self.saldo += cantidad

    def retirar_dinero(self, cantidad):
        self._validar_cantidad(cantidad)
        if cantidad > self.saldo:
            raise SaldoInsuficienteError(f"{self.nombre} no tiene saldo suficiente para retirar {cantidad}")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        # Interpretación: alicia.transferir_dinero(bob, 80) saca 80 del saldo de bob y lo añade al de alicia.
        if otro_usuario is self:
            raise ValueError("No puedes transferirte dinero a ti mismo")
        self._validar_cantidad(cantidad)
        if cantidad > otro_usuario.saldo:
            raise SaldoInsuficienteError(f"{otro_usuario.nombre} no tiene saldo suficiente para transferir {cantidad}")
        # Compruebo todo antes de cambiar saldos: si falla, ninguno cambia y el dinero total se conserva.
        otro_usuario.saldo -= cantidad
        self.saldo += cantidad


if __name__ == "__main__":
    # Caso de uso del ejercicio 34.
    arbol = Arbol()
    arbol.crecer_tronco()
    arbol.nueva_rama()
    arbol.crecer_ramas()
    arbol.nueva_rama()
    arbol.nueva_rama()
    arbol.quitar_rama(2)
    print(arbol.info_arbol())

    # Caso de uso del ejercicio 35.
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)
    bob.agregar_dinero(20)
    try:
        # Con el enunciado tal cual, Bob tiene 70 y no puede transferir 80. La operación se rechaza.
        alicia.transferir_dinero(bob, 80)
    except SaldoInsuficienteError as error:
        print(f"Transferencia rechazada: {error}")
    alicia.retirar_dinero(50)
    print(f"Saldos: {alicia.nombre} {alicia.saldo}, {bob.nombre} {bob.saldo}")
