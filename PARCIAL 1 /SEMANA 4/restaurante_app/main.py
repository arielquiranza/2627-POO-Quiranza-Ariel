
# ARCHIVO PRINCIPAL: main.py
# ----------------------------------------------------------
# Punto de entrada del sistema de gestión de restaurante.
# Crea instancias de Producto y Cliente, las registra en
# Restaurante y muestra los resultados en consola.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def ejecutar_sistema():
    # Crear la instancia principal del servicio de restaurante
    mi_restaurante = Restaurante("Sabor Amazónico")

    # Crear objetos de tipo Producto
    producto1 = Producto("P01", "Maito de Tilapia", 6.50, "Plato fuerte")
    producto2 = Producto("P02", "Jugo de Carambola", 2.00, "Bebida")
    producto3 = Producto("P03", "Empanada de Verde", 1.50, "Entrada")

    # Registrar productos en el restaurante
    mi_restaurante.registrar_producto(producto1)
    mi_restaurante.registrar_producto(producto2)
    mi_restaurante.registrar_producto(producto3)

    # Crear objetos de tipo Cliente
    cliente1 = Cliente("1002458912", "Carlos Mendoza", "Mesa 2")
    cliente2 = Cliente("1718293041", "Valeria Paredes", "Mesa 5")

    # Registrar clientes en el restaurante
    mi_restaurante.registrar_cliente(cliente1)
    mi_restaurante.registrar_cliente(cliente2)

    # Demostrar uso de método adicional en un modelo
    cliente1.actualizar_mesa("Mesa 4")

    # Mostrar resumen y registros en consola
    print(mi_restaurante)
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    ejecutar_sistema()