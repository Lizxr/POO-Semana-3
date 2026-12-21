# Programa principal del sistema de mascotas con POO.
# Se importa la clase Mascota desde el archivo mascota.py.

from mascota import Mascota


def main():
    # Se crean dos objetos de la clase Mascota.
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Se ejecutan los metodos de cada objeto.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()
