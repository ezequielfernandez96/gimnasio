# front.py

from models import Alumno
from conexion import conectar


def menu():

    while True:

        print("\n----- GIMNASIO -----")
        print("1 - Agregar alumno")
        print("2 - Ver alumnos")
        print("3 - Salir")

        opcion = input("Seleccione: ")

        # ==================================
        # AGREGAR ALUMNO
        # ==================================

        if opcion == "1":

            nombre = input("Nombre: ")
            curso = input("Curso: ")

            alumno = Alumno(
                nombre,
                curso
            )

            conexion = conectar()

            cursor = conexion.cursor()

            sql = """
            INSERT INTO alumnos(nombre,curso)
            VALUES(%s,%s)
            """

            valores = (
                alumno.nombre,
                alumno.curso
            )

            cursor.execute(
                sql,
                valores
            )

            conexion.commit()

            print("Alumno guardado")

            cursor.close()
            conexion.close()

        # ==================================
        # VER ALUMNOS
        # ==================================

        elif opcion == "2":

            conexion = conectar()

            cursor = conexion.cursor()

            cursor.execute(
                "SELECT * FROM alumnos"
            )

            alumnos = cursor.fetchall()

            print("\nLISTA DE ALUMNOS")

            for alumno in alumnos:

                print(alumno)

            cursor.close()
            conexion.close()

        # ==================================
        # SALIR
        # ==================================

        elif opcion == "3":

            print("Programa finalizado")

            break

        else:

            print("Opcion incorrecta")