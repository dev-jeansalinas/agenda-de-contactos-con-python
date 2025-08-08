def mostrar_menu():
    print("\nAgenda de contactos")
    print("1.Agregar nuevo contacto")
    print("2.Eliminar contacto existente")
    print("3.Buscar contacto")
    print("4.Lista de contactos")
    print("5.Salir del programa")


def agregar_contacto(agenda):
    nombre = input("Escriba el nombre de la persona: ")
    correo = input("Escriba el correo de la persona: ")
    telefono = input("Escriba el nuúmero de contacto de la persona: ")

    agenda[nombre.lower()] = {"correo": correo, "telefono": telefono}
    print(f"Se ha agregado el contacto {nombre.capitalize()} exitosamente")


def elimimar_contacto(agenda):
    nombre = (
        input("Escriba el nombre del contacto que desea eliminar: ").strip().lower()
    )

    if nombre in agenda:
        del agenda[nombre]
        print(f"Se ha eliminado exitosamente el contacto de {nombre.capitalize()}")
    else:
        print(f"No se ha encontrado el conacto de {nombre.capitalize()}")


def buscar_contacto(agenda):
    nombre = input("Escriba el nombre del contacto que desea buscar: ").strip().lower()
    if nombre in agenda:
        info = agenda[nombre]
        print(f"Nombre: {nombre.capitalize()}")
        print(f"Correo: {info['correo']}")
        print(f"Telefono: {info['telefono']}")
    else:
        print(f"No se ha encontrado el contacto de: {nombre.capitalize()}")


def listar_contactos(agenda):
    if agenda:
        print("\nlista de Contactos: ")
        for nombre, info in agenda.items():
            print(f"Nombre: {nombre.capitalize()}")
            print(f"Correo: {info['correo']}")
            print(f"Telefono: {info['telefono']}")
            print("-" * 20)
    else:
        print("\nLa agenda aún esta vacia")


def eleccion_opciones():
    agenda = {}
    mostrar_menu()
    while True:
        opcion = input("Por favor escoja una opcion: ")
        if opcion == "1":
            agregar_contacto(agenda)
        elif opcion == "2":
            elimimar_contacto(agenda)
        elif opcion == "3":
            buscar_contacto(agenda)
        elif opcion == "4":
            listar_contactos(agenda)
        elif opcion == "5":
            print("Saliendo de la agenda de contactos")
            break
        else:
            print("Por favor escoja una opcion valida")


eleccion_opciones()