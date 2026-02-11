import datetime

class Asignatura:
    def __init__(self, nombre: str, creditos: float, curso: int[1:4], cuatrimestre: int[1:2]):
        self.nombre = nombre
        self.creditos = creditos
        self.curso = curso
        self.cuatrimestre = cuatrimestre
    
    def set_curso(self, nuevo_curso):  #Curso = Nuevo curso
        self.curso = nuevo_curso
    
    def set_cuatrimestre(self, nuevo_cuatrimestre):  #Cuatrimestre = Nuevo cuatrimestre
        self.cuatrimestre = nuevo_cuatrimestre

class Persona:
    def __init__(self, nombre: str, apellidos: str, dni: str, fechaNac: datetime.date):
        self.nombre = nombre
        self.apellidos = apellidos
        self.dni = dni
        self.fechaNac = fechaNac
    def getEdad(self):         #Restamos la fecha actual - fecha de nacimiento
        return (datetime.date.today() - self.fechaNac).days //365

class Alumno(Persona):
    def __init__(self, nombre: str, apellidos: str, dni: str, fechaNac: datetime.date, grupo: int):
        super().__init__(nombre, apellidos, dni, fechaNac)
        self.asignaturas = []
        self.grupo = grupo

    def set_grupo(self, nuevo_grupo):
        self.grupo = nuevo_grupo

    def getNumeroCreditosSuperados(self):
        return sum(a[0].creditos for a in self.asignaturas if a[1] > 5) #Recorremos las asignaturas de alumno, si la nota es mayor que 5, sumamos los creditos de dicha asignatura.

    def getNotaMedia(self):
        return sum(a[1] for a in self.asignaturas)/len(self.asignaturas)

class Profesor(Persona):
    def __init__(self, nombre: str, apellidos: str, dni: str, fechaNac: datetime.date, nombreAsignatura: str):
        super().__init__(nombre, apellidos, dni, fechaNac)
        self.nombreAsignatura = nombreAsignatura
        self.alumnos = []

    def set_nota_alumno(self, dni: str, nueva_nota: float):
        for a in self.alumnos:
            if dni == a.dni:
                for i,n in enumerate(a.asignaturas):
                    if self.nombreAsignatura == n[0]:
                        a.asignaturas[i] = (n[0], nueva_nota)    #Puede que no funcione, pues la nota se guarda en una tupla ==> (Asignatura, tupla)