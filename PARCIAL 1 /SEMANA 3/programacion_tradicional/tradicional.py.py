# programacion_tradicional/tradicional.py
# Gestión básica de mascotas mediante Programación Tradicional
# (variables y funciones, sin clases ni objetos).


def registrar_mascota():
    """Solicita por teclado los datos mínimos de una mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (en años): ").strip())
            if edad < 0:
                print("La edad no puede ser un número negativo. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido para la edad.")

    return nombre, especie, edad


def mostrar_informacion_mascota(nombre, especie, edad):
    """Muestra la información registrada de la mascota de forma organizada."""
    print("\n--- Datos de la mascota ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} {'año' if edad == 1 else 'años'}")
    print("---------------------------\n")


def main():
    """Ejecuta el flujo principal de registro y consulta de mascotas."""
    print("=== Sistema de Gestión de Mascotas (Programación Tradicional) ===")
    mascotas = []

    while True:
        datos_mascota = registrar_mascota()
        mascotas.append(datos_mascota)

        opcion = input("¿Desea registrar otra mascota? (s/n): ").strip().lower()
        if opcion != "s":
            break

    print("\n=== Mascotas registradas ===")
    for indice, (nombre, especie, edad) in enumerate(mascotas, start=1):
        print(f"Registro #{indice}:")
        mostrar_informacion_mascota(nombre, especie, edad)


if __name__ == "__main__":
    main()