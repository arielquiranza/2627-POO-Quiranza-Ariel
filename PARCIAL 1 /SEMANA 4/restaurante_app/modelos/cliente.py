# CLASE: Cliente
# ----------------------------------------------------------
# Representa a una persona registrada que consume o realiza
# pedidos dentro del restaurante.


class Cliente:
    def __init__(self, cedula, nombre, mesa_habitual="Sin asignar"):
        """
        Inicializa un nuevo objeto Cliente.

        Parámetros:
            cedula (str): Identificación o cédula del cliente.
            nombre (str): Nombre completo del cliente.
            mesa_habitual (str): Mesa preferida o asignada (opcional).
        """
        self.cedula = cedula
        self.nombre = nombre
        self.mesa_habitual = mesa_habitual

    def actualizar_mesa(self, nueva_mesa):
        """
        Actualiza la mesa asignada al cliente.
        """
        self.mesa_habitual = nueva_mesa

    def __str__(self):
        """
        Define la representación en texto del objeto Cliente.
        """
        return f"Cliente: {self.nombre} | Cédula: {self.cedula} | Mesa: {self.mesa_habitual}"