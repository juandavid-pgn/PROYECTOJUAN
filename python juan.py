def agregar_animal(inventario, disponibles):
    """
    Agrega un animal al inventario.
    """
    try:
        nombre = input("Nombre del animal: ").lower()

        if nombre in inventario:
            print("El animal ya existe.")
            return

        peso = float(input("Peso: "))
        edad = float(input("Edad: "))
        leche = float(input("Producción de leche: "))
        embarazo = float(input("Tiempo de embarazo: "))
        crias = float(input("Cantidad de crías: "))

        if peso < 0 or edad < 0 or leche < 0 or embarazo < 0 or crias < 0:
            raise ValueError

        inventario[nombre] = {
            "peso": peso,
            "edad": edad,
            "leche": leche,
            "embarazo": embarazo,
            "crias": crias
        }

        disponibles.add(nombre)

        print("Animal agregado correctamente.")

    except ValueError:
        print("Error: datos inválidos.")


def eliminar_animal(inventario, disponibles):
    """
    Elimina un animal.
    """
    try:
        nombre = input("Nombre del animal a eliminar: ").lower()

        del inventario[nombre]
        disponibles.discard(nombre)

        print("Animal eliminado.")

    except KeyError:
        print("El animal no existe.")


def mostrar_animales(inventario):
    """
    Muestra todos los animales registrados.
    """
    if len(inventario) == 0:
        print("No hay animales registrados.")
        return

    print("\n===== INVENTARIO =====")

    for nombre, datos in inventario.items():

        print(f"""
Nombre: {nombre}
Peso: {datos["peso"]} kg
Edad: {datos["edad"]} años
Producción de leche: {datos["leche"]} litros
Tiempo embarazo: {datos["embarazo"]} meses
Crías: {datos["crias"]}
-----------------------------
""")


def actualizar_animal(inventario):
    """
    Actualiza datos de un animal.
    """
    try:
        nombre = input("Nombre del animal: ").lower()

        if nombre not in inventario:
            print("El animal no existe.")
            return

        peso = float(input("Nuevo peso: "))
        edad = float(input("Nueva edad: "))
        leche = float(input("Nueva producción de leche: "))

        if peso < 0 or edad < 0 or leche < 0:
            raise ValueError

        inventario[nombre]["peso"] = peso
        inventario[nombre]["edad"] = edad
        inventario[nombre]["leche"] = leche

        print("Datos actualizados.")

    except ValueError:
        print("Datos inválidos.")

    except KeyError:
        print("Error al actualizar.")


def resumen(inventario, disponibles):
    """
    Genera resumen del sistema.
    """
    try:
        total = len(inventario)
        disp = len(disponibles)
        no_disp = total - disp

        suma = 0

        for datos in inventario.values():
            suma += datos["leche"]

        promedio = suma / total if total > 0 else 0

        print("\n===== RESUMEN =====")

        print(f"Total animales: {total}")
        print(f"Disponibles: {disp}")
        print(f"No disponibles: {no_disp}")
        print(f"Promedio leche: {promedio:.2f} litros")

    except (ValueError, KeyError):
        print("Error en el cálculo.")


def menu(inventario, disponibles):
    """
    Menú principal.
    """

    while True:

        print("""
======== MENU ========

1. Agregar animal
2. Mostrar animales
3. Actualizar animal
4. Eliminar animal
5. Resumen
6. Salir

======================
""")

        try:
            opcion = int(input("Seleccione una opción: "))

            match opcion:

                case 1:
                    agregar_animal(inventario, disponibles)

                case 2:
                    mostrar_animales(inventario)

                case 3:
                    actualizar_animal(inventario)

                case 4:
                    eliminar_animal(inventario, disponibles)

                case 5:
                    resumen(inventario, disponibles)

                case 6:
                    print("Saliendo del sistema...")
                    break

                case _:
                    print("Opción inválida.")

        except ValueError:
            print("Debe ingresar un número.")

        except IndexError:
            print("Error en la opción.")


# =========================
# INVENTARIO INICIAL
# =========================

inventario = {

    "linda": {
        "peso": 520,
        "edad": 4,            
        "leche": 18,
        "embarazo": 9,         
        "crias": 2
    },

    "chamisa": {
        "peso": 480,
        "edad": 5,
        "leche": 15,
        "embarazo": 9,
        "crias": 3
    },

    "lola": {
        "peso": 500,
        "edad": 3,
        "leche": 20,
        "embarazo": 9,
        "crias": 1
    },

    "yulieth": {
        "peso": 530,
        "edad": 6,
        "leche": 17,
        "embarazo": 9,
        "crias": 4
    },

    "berta": {
        "peso": 510,
        "edad": 5,
        "leche": 19,
        "embarazo": 9,
        "crias": 2
    },

    "mamaberta": {
        "peso": 560,
        "edad": 7,
        "leche": 16,
        "embarazo": 9,
        "crias": 5
    },

    "yegua": {
        "peso": 470,
        "edad": 4,
        "leche": 14,
        "embarazo": 9,
        "crias": 2
    },

    "rosa": {
        "peso": 495,
        "edad": 3,
        "leche": 21,
        "embarazo": 9,
        "crias": 1
    },

    "karen": {
        "peso": 515,
        "edad": 5,
        "leche": 18,
        "embarazo": 9,
        "crias": 3
    },

    "peluda": {
        "peso": 540,
        "edad": 6,
        "leche": 17,
        "embarazo": 9,
        "crias": 4
    },

    "fortuna": {
        "peso": 525,
        "edad": 4,
        "leche": 22,
        "embarazo": 9,
        "crias": 2
    },

    "reina": {
        "peso": 550,
        "edad": 7,
        "leche": 20,
        "embarazo": 9,
        "crias": 5
    },

    "gladix": {
        "peso": 505,
        "edad": 5,
        "leche": 18,
        "embarazo": 9,
        "crias": 3
    },

    "osca": {
        "peso": 490,
        "edad": 4,
        "leche": 16,
        "embarazo": 9,
        "crias": 2
    }
}

# Conjunto de animales disponibles

disponibles = set(inventario.keys())

# Ejecutar sistema

menu(inventario, disponibles)