# CLASE: Producto
# Representa un plato, bebida o producto disponible dentro
# del catálogo del restaurante.

class Producto:
    def __init__(self, codigo, nombre, precio, categoria):
        """
        Inicializa un nuevo objeto Producto.

        Parámetros:
            codigo (str): Código identificador del producto.
            nombre (str): Nombre del plato o bebida.
            precio (float): Precio unitario en dólares.
            categoria (str): Tipo de producto (ej. Entrada, Plato fuerte, Bebida).
        """
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def obtener_detalle(self):
        """
        Devuelve una descripción breve con categoría, nombre y precio.
        """
        return f"[{self.categoria}] {self.nombre} - ${self.precio:.2f}"

    def __str__(self):
        """
        Define cómo se muestra el producto al imprimirlo en consola.
        """
        return f"({self.codigo}) {self.nombre} - ${self.precio:.2f} [{self.categoria}]"