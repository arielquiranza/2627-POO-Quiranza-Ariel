# programacion_poo/main.py

from mascota import Mascota


def main() -> None:
    """Crea instancias de Mascota y ejecuta sus métodos."""
    print("=== Sistema de Gestión de Mascotas (POO) ===\n")

    # Se crean al menos dos objetos de la clase Mascota
    mascota1 = Mascota(nombre="Rocky", especie="Perro", edad=4)
    mascota2 = Mascota(nombre="Michi", especie="Gato", edad=2)
    mascota3 = Mascota(nombre="Chanchito", especie="Cerdo", edad=1)

    lista_mascotas = [mascota1, mascota2, mascota3]

    for mascota in lista_mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print("-" * 55)


if __name__ == "__main__":
    main()