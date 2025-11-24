from personas import *
from registro import RegistroPersonas


def menu():
    registro = RegistroPersonas()

    while True:
        print("\n--- MENÚ ---")
        print("1. Agregar estudiante")
        print("2. Agregar profesor")
        print("3. Mostrar registros")
        print("4. Borrar persona por documento")
        print("5. modificar documento")
        print("0. Salir")
        

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- Agregar Estudiante ---")
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            documento = input("Documento: ")
            correo = input("Correo: ")
            persona = Estudiante(nombre, edad, documento, correo)
            registro.agregar_persona(persona)
            print("\nEstudiante registrado con éxito.\n")

        elif opcion == "2":
            print("\n--- Agregar Profesor ---")
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            documento = input("Documento: ")
            correo = input("Correo: ")
            persona = Profesor(nombre, edad, documento, correo)
            registro.agregar_persona(persona)
            print("\nProfesor registrado con éxito.\n")

        elif opcion == "3":
            registro.mostrar_registros()

        elif opcion == "4":
            documento = input("Ingrese el documento a borrar: ")
            if registro.borrar_por_documento(documento):
                print("\nPersona borrada correctamente.\n")
            else:
                print("\nNo se encontró una persona con ese documento.\n")
        elif opcion == "5":
            documento = input("ingrese documento a persona a modficar:")

            if registro.modificar(documento):
                print("persona modficada correctamente")

            else:
                print("persona no se pudo modficar")

            



        elif opcion == "0":
            print("Saliendo...")
            break

        else:
            print("Opción no válida.\n")


menu()
