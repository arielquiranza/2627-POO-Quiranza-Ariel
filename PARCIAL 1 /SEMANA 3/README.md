# Práctica Semana 3: Programación Tradicional vs. Programación Orientada a Objetos

**Estudiante:** Quiranza Landazuri Denis Ariel  
**Asignatura:** Programación Orientada a Objetos  

## Descripción de los programas

- **`programacion_tradicional/tradicional.py`**: Resuelve el registro y visualización de mascotas (nombre, especie y edad) mediante funciones, variables, estructuras de control y entrada de datos por teclado, sin utilizar clases ni objetos.
- **`programacion_poo/mascota.py` y `programacion_poo/main.py`**: Resuelve el mismo problema aplicando Programación Orientada a Objetos. Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`, instanciando objetos en `main.py` para ejecutarlos.

## Reflexión sobre las diferencias encontradas

Al comparar ambos enfoques sobre el mismo problema se observan diferencias clave:

- **Organización del código**: En la programación tradicional el trabajo se divide en funciones que manipulan variables o tuplas; en la POO, los datos (atributos) y los comportamientos (métodos) se agrupan dentro de la clase `Mascota`.
- **Abstracción y legibilidad**: La clase `Mascota` representa directamente una entidad con sus acciones propias (como `hacer_sonido()`), haciendo el código más claro y fácil de entender.
- **Mantenimiento y escalabilidad**: La POO facilita ampliar el sistema con nuevos atributos o métodos sin desordenar el flujo general, mientras que la programación tradicional sigue siendo práctica y directa para programas pequeños o lineales.
-