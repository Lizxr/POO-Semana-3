# Clase Mascota: representa la informacion y acciones basicas de una mascota.

class Mascota:
    """Modelo de una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        # Atributos que describen a cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos del objeto."""
        print("\n--- Informacion de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} anio(s)")

    def hacer_sonido(self):
        """Muestra un sonido de acuerdo con la especie."""
        sonidos = {
            "perro": "Guau guau",
            "gato": "Miau",
            "vaca": "Muuu",
            "ave": "Pio pio"
        }
        sonido = sonidos.get(self.especie.lower(), "La mascota hace un sonido.")
        print(f"{self.nombre} dice: {sonido}")
