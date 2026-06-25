# models.py

# ==========================
# CLASE PADRE
# ==========================

class Persona:

    def __init__(self, nombre):

        self.nombre = nombre


# ==========================
# CLASE HIJA
# ==========================

class Alumno(Persona):

    def __init__(self, nombre, curso):

        # heredamos nombre
        super().__init__(nombre)

        self.curso = curso