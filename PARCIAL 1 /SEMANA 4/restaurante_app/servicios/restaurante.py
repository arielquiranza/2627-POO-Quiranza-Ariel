# CLASE: Restaurante
# Gestiona las operaciones principales del restaurante:
# registrar productos y clientes, y mostrar la información
# almacenada en el sistema.
from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    def __init__(self, nombre_restaurante):
        """
        Inicializa el servicio del restaurante con listas vacías
        para productos y clientes.
        """
        self.nombre_restaurante = nombre_restaurante
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        """
        Agrega un objeto Producto a la lista de productos del restaurante.
        """
        if isinstance(producto, Producto):
            self.productos.append(producto)

    def registrar_cliente(self, cliente):
        """
        Agrega un objeto Cliente a la lista de clientes registrados.
        """
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)

    def mostrar_productos(self):
        """
        Imprime en consola todos los productos registrados.
        """
        print(f"\n--- Productos registrados en {self.nombre_restaurante} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        """
        Imprime en consola todos los clientes registrados.
        """
        print(f"\n--- Clientes registrados en {self.nombre_restaurante} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(cliente)

    def __str__(self):
        """
        Resumen general del estado actual del restaurante.
        """
        return (
            f"Restaurante '{self.nombre_restaurante}' | "
            f"Productos: {len(self.productos)} | Clientes: {len(self.clientes)}"
        )