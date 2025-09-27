#almacenar estudiantes
estudiantes = []

# Lista de materias
MATERIAS_FIJAS = [
    "Programacion logica funcional",
    "Sistemas programables",
    "Conmutación enrutamiento en redes de datos",
    "Gestion de proyectos"
]


#agrega un estudiante
def agregar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")
    edad = int(input("Ingrese la edad del estudiante: "))

    materias = []
    for materia in MATERIAS_FIJAS:
        calificacion = float(input(f"Ingrese la calificacion de {materia}: "))
        materias.append({"materia": materia, "calificacion": calificacion})

    estudiante = {
        "nombre": nombre, "edad": edad,"materias": materias
    }
    estudiantes.append(estudiante)
    print(f"\n Estudiante {nombre} agregado con exito.\n")


#elimina un estudiante por nombre
def eliminar_estudiante():
    nombre = input("Ingrese el nombre del estudiante a eliminar: ")
    for estudiante in estudiantes:
        if estudiante["nombre"].lower() == nombre.lower():
            estudiantes.remove(estudiante)
            print(f"\n Estudiante {nombre} eliminado con exito.\n")
            return
    print(f"\n No se encontro un estudiante con el nombre {nombre}.\n")


# modifica calificacion
def modificar_calificacion():
    nombre = input("Ingrese el nombre del estudiante: ")
    for estudiante in estudiantes:
        if estudiante["nombre"].lower() == nombre.lower():
            print(f"\nMaterias de {nombre}:")
            for i, materia in enumerate(estudiante["materias"], start=1):
                print(f"{i}. {materia['materia']} - {materia['calificacion']}")

            opcion = int(input("\nIngrese el numero de la materia a modificar: "))
            if 1 <= opcion <= len(estudiante["materias"]):
                nueva_cal = float(input("Ingrese la nueva calificacion: "))
                estudiante["materias"][opcion - 1]["calificacion"] = nueva_cal
                print(f"\n Calificacion actualizada con exito.\n")
            else:
                print("\n Opcion invalida.\n")
            return
    print(f"\n No se encontro un estudiante con el nombre {nombre}.\n")


# calcula el promedio
def promedio_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")
    for estudiante in estudiantes:
        if estudiante["nombre"].lower() == nombre.lower():
            calificaciones = [m["calificacion"] for m in estudiante["materias"]]
            promedio = sum(calificaciones) / len(calificaciones)
            print(f"\n El promedio de {nombre} es: {promedio:.2f}\n")
            return
    print(f"\n No se encontro un estudiante con el nombre {nombre}.\n")


# muestra todos los estudiantes
def mostrar_estudiantes():
    if not estudiantes:
        print("\n No hay estudiantes registrados.\n")
        return

    print("\n Lista de estudiantes:")
    for est in estudiantes:
        print(f"- {est['nombre']} ({est['edad']} años)")
        for m in est["materias"]:
            print(f"   {m['materia']}: {m['calificacion']}")
    print()


# menu
def menu():
    while True:
        print("===== MENÚ =====")
        print("1. Agregar estudiante")
        print("2. Eliminar estudiante")
        print("3. Modificar calificacion")
        print("4. Calcular promedio")
        print("5. Mostrar estudiantes")
        print("6. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            eliminar_estudiante()
        elif opcion == "3":
            modificar_calificacion()
        elif opcion == "4":
            promedio_estudiante()
        elif opcion == "5":
            mostrar_estudiantes()
        elif opcion == "6":
            print("\n Saliendo del programa...")
            break
        else:
            print("\n Opción invalida, intente de nuevo.\n")


# Ejecuta el menu
menu()
