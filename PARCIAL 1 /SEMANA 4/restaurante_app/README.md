# Sistema Básico de Gestión de Restaurante (`restaurante_app`)

- **Estudiante:** Quiranza Landazuri Denis Ariel
- **Asignatura:** Programación Orientada a Objetos — Paralelo "C"
- **Institución:** Universidad Estatal Amazónica (UEA)

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión de restaurante en Python aplicando Programación Orientada a Objetos. Permite modelar productos (platos, bebidas o entradas) y clientes registrados, y administrarlos mediante una clase de servicio que centraliza el registro y la visualización de datos en consola.

## Estructura del proyecto

- `modelos/producto.py`: Define la clase `Producto` con sus atributos (`codigo`, `nombre`, `precio`, `categoria`), constructor `__init__`, método `obtener_detalle()` y representación en texto mediante `__str__`.
- `modelos/cliente.py`: Define la clase `Cliente` con sus atributos (`cedula`, `nombre`, `mesa_habitual`), constructor `__init__`, método `actualizar_mesa()` y representación mediante `__str__`.
- `servicios/restaurante.py`: Define la clase `Restaurante`, encargada de almacenar y gestionar las listas de productos y clientes registrados, así como de mostrar su información.
- `main.py`: Punto de arranque del programa donde se importan las clases, se instancian objetos, se registran en `Restaurante` y se ejecuta la demostración en consola.
- `README.md`: Documentación general del proyecto.