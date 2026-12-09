
class Mascota:
    """Representa una mascota con atributos básicos y métodos de comportamiento."""

    def __init__(self, nombre: str, especie: str, edad: int):
        # Atributos de la mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra la información de la mascota de forma organizada."""
        print(
            f"Nombre: {self.nombre} | Especie: {self.especie} | "
            f"Edad: {self.edad} {'año' if self.edad == 1 else 'años'}"
        )

    def hacer_sonido(self) -> None:
        """Abstrae el sonido característico de la mascota según su especie."""
        especie_limpia = self.especie.strip().lower()

        if especie_limpia in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_limpia in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_limpia in ("cerdo", "chancho", "puerco"):
            sonido = "¡Oink, oink!"
        elif especie_limpia in ("ave", "pájaro", "pajaro", "loro"):
            sonido = "¡Pío, pío!"
        elif especie_limpia in ("vaca", "bovino"):
            sonido = "¡Muuu!"
        else:
            sonido = "Emite un sonido característico."

        print(f"{self.nombre} ({self.especie}) hace sonido: {sonido}")