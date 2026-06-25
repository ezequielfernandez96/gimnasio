# conexion.py

import mysql.connector

def conectar():

    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1138002053", # cambiar por tu contraseña
        database="gimnasio"
    )

    return conexion