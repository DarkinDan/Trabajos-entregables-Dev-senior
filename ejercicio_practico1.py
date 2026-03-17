def registrar_estudiante()->list[str,int,float,float,float]:
    list_datos= []
    nombre=input("Ingrese el nombre del estudiante: ")
    list_datos.append(nombre)
    edad=int(input("Ingrese la edad: "))
    list_datos.append(edad)
    for i in range(0,3):
        nota=float(input(f"Ingrese la nota {i+1}: "))
        nota_validada=limitante_notas(nota)
        list_datos.append(nota_validada)
    return list_datos
def limitante_notas(note):
    while note > 5.0 or note < 0.0:
        print("Este parcero iske tin!")
        note= float(input("Ingrese una nota valida (entre 0 y 5): "))
    return  note

def calcular_promedio(n1,n2,n3):
    promedio1 = (n1+n2+n3)/3
    return promedio1
def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprovado"
    elif promedio >= 3.0 and promedio <4.0:
        return "Recuperacion"
    else: 
        return "Reprobado"

def director_de_orquesta():
    menu= """
    1. Registrar estudiante
    2. Salir
    """
    while True:
        print(menu)
        opcion= int(input("Ingrese una opcion: "))
        match opcion:
            case 1:
                lista_estudiante = registrar_estudiante()
                print(f"Nombre del estudiante:{lista_estudiante[0]}")
                print(f"Edad del estudiante:{lista_estudiante[1]}")
                print(f"Nota1 del estudiante:{lista_estudiante[2]}")
                print(f"Nota2 del estudiante:{lista_estudiante[3]}")
                print(f"Nota3 del estudiante:{lista_estudiante[4]}")                
            case 2:
                break  
director_de_orquesta()     