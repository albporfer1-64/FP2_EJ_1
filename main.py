from ClassAsignaturaPersonaAlumnoProfesor import *
import csv

def CargarDatosColegio():
    dict_asignaturas={}

    with open("asignaturas.csv", "r", encoding="utf-8") as f:
        lector = csv.reader(f)
        next(lector)
        # Ponemos las asignaturas en un diccionario: clave ==> Nombre de la asignatura, valor ==> Objeto.
        for fila in lector:
            a = Asignatura(fila[0], float(fila[1]), int(fila[2]), int(fila[3]))
            dict_asignaturas[fila[0]] = a

    dict_alumnos={}

    with open("alumnos.csv", "r", encoding = "utf-8") as f:
        lector = csv.reader(f)
        next(lector)
            #Creamos los alumnos y los metemos en un diccionario.
        for fila in lector:
            alu = Alumno(fila[0], fila[1], fila[2], fila[3], int(fila[4]))
            dict_alumnos[fila[2]] = alu

    with open('notas.csv', 'r', encoding='utf-8') as f:
        lector = csv.reader(f)
        next(lector)
        for fila in lector:
            # fila: [dni_alumno, nombre_asignatura, nota]
            dni, nom_asig, nota = fila[0], fila[1], float(fila[2])
            if dni in dict_alumnos and nom_asig in dict_asignaturas:
                # Accedemos al objeto alumno y añadimos la tupla (objeto_asig, nota)
                dict_alumnos[dni].asignaturas.append((dict_asignaturas[nom_asig], nota))

    #Creamos al profesor y ponemos a todos los alumnos en su lista.
    profe = Profesor("Sánchez", "Ricardo", "99999999Z", "1980-05-15", "Programación 1")
    profe.alumnos = list(dict_alumnos.values()) # Convertimos los valores del dict en una lista

    print(f"\nProfesor: {profe.nombre} {profe.apellidos}")
    print(f"Asignatura impartida: {profe.nombreAsignatura}")
    print("-" * 60)
    print(f"{'DNI':<10} | {'NOMBRE COMPLETO':<25} | {'MEDIA':<6} | {'CRÉDITOS'}")
    print("-" * 60)

    for alu in profe.alumnos:
        nombre_completo = f"{alu.nombre} {alu.apellidos}"
        print(f"{alu.dni:<10} | {nombre_completo:<25} | {alu.getNotaMedia():.2f}  | {alu.getNumeroCreditosSuperados()}")

# Ejecutamos el programa
if __name__ == "__main__":
    CargarDatosColegio()
