class Mascota:
    def __init__(self, nombre, especie, edad):
        # Atributos del objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método 1: presenta la información de la mascota
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    # Método 2: simula que la mascota cumple años
    def cumplir_anos(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tiene {self.edad} años.")


# Creación de al menos dos objetos diferentes a partir de la clase Mascota
mascota1 = Mascota("Luna", "Perra", 2)
mascota2 = Mascota("Milo", "Gato", 1)

# Uso de los métodos con ambos objetos
mascota1.mostrar_informacion()
mascota1.cumplir_anos()

print("-" * 40)

mascota2.mostrar_informacion()
mascota2.cumplir_anos()