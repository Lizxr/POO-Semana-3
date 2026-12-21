# Tarea Semana 3: Comparacion entre Programacion Tradicional y POO en Python

**Estudiante:** Lizardo Sebastián Veliz Villamar  
**Asignatura:** Programacion Orientada a Objetos  
**Tema:** Sistema de gestion de mascotas

## Descripcion del proyecto

Este proyecto presenta dos soluciones en Python para registrar y mostrar informacion basica de mascotas: nombre, especie y edad. El mismo problema se desarrolla utilizando Programacion Tradicional y Programacion Orientada a Objetos (POO), con el fin de comparar la organizacion del codigo.

## Estructura del repositorio

```text
Tarea_Semana_3_Mascotas/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Programa 1: Programacion Tradicional

El archivo `tradicional.py` utiliza variables y funciones para solicitar por teclado el nombre, la especie y la edad de una mascota. Luego muestra los datos de forma organizada. No utiliza clases ni objetos.

Para ejecutarlo:

```bash
python tradicional.py
```

## Programa 2: Programacion Orientada a Objetos

La solucion POO se divide en dos archivos:

- `mascota.py`: contiene la clase `Mascota`, sus atributos (`nombre`, `especie` y `edad`) y los metodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: importa la clase, crea dos objetos de tipo `Mascota` y ejecuta sus metodos.

Para ejecutarlo, desde la carpeta `programacion_poo`:

```bash
python main.py
```

## Reflexion

Al desarrollar ambos programas pude observar que la Programacion Tradicional permite resolver el problema de manera sencilla mediante variables y funciones. Es una alternativa facil de comprender cuando se trabaja con tareas pequeñas.

En cambio, la Programacion Orientada a Objetos organiza la informacion y las acciones dentro de una clase. Cada objeto puede tener sus propios atributos y utilizar los metodos definidos. Esto facilita reutilizar el codigo y mantenerlo organizado cuando el programa crece o necesita manejar varias mascotas.

En conclusion, ambos enfoques permiten resolver el mismo problema, pero la POO ofrece una estructura mas ordenada y facil de ampliar para proyectos de mayor tamaño.
