alumnos = ['Noelia', 'Walter', 'Jorge', 'Magali', 'Matias', 'Lucia', 'David', 'Ana', 'Carlos', 'Cesar']

def mostrar_alumnos(nombres):
    for n in nombres:
        print(n)

mostrar_alumnos(alumnos)

def buscar_alumno(nombre):
    alumno = input("Escriba el nombre del alumno que busca: ")
    if alumno in nombre:
            print("El alumno ", alumno, "Esta en la lista")
    else:
        print("El alumno", alumno, "no esta en la lista")

buscar_alumno(alumnos)