# Sistema de gestion de mascotas - Programacion Tradicional
# Este programa utiliza variables y funciones, sin clases ni objetos.

def registrar_mascota():
    """Solicita al usuario los datos de una mascota y los devuelve."""
    print("\n--- Registro de mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    # Validar que la edad sea un numero entero no negativo.
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente nuevamente.")
                continue
            break
        except ValueError:
            print("Ingrese una edad valida usando numeros enteros.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada los datos registrados."""
    print("\n--- Informacion de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} anio(s)")


def main():
    # Se registran y muestran los datos usando funciones y variables.
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()
