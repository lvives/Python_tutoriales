
def validarSueldo():
    while True:
        try:

            sueldo=float(input("Ingrese ek sueldo en S/. : "))
            if sueldo>0:
                return sueldo
        except ValueError:
            print("Debe ingresar un valor numérico")
        
def validarMes():
    while True:
        try:
            mes=int(input("Ingrese los meses trabajados : "))
            if mes>0:
                break
        except ValueError:
            print("Debe ingresar un valor numérico")
    return mes

def validarAsignacion():
    while True:
        asignacion=input("¿Tiene asignación familiar (S/N): ").upper()
        if asignacion=='S' or asignacion=='N':
            return asignacion
        else:
            print("Debe ingresar solo S o N ")
    

def agregarTrabajador(trabajadores):
    nombre=input("Ingrese el nombre del trabajador: ")
    sueldo=validarSueldo()
    meses=validarMes()
    asignacion=validarAsignacion()
    #Creamos un diccionario del trabajador
    trabajador={
        "nombre":nombre,
        "sueldo":sueldo,
        "meses":meses,
        "asignacion":asignacion
    }
    #agregamos el diccionadore trabajador a la lista de trabajadores
    trabajadores.append(trabajador)
    print("Trabajador agregado exitosamente")

def calcularCTS(trabajador):
    sueldoBase=trabajador["sueldo"]
    if trabajador["asignacion"]=='S':
        sueldoBase+=120
    cts=(sueldoBase/12)*trabajador["meses"]
    return cts


    
def mostrarReporte(trabajadores):
    if len(trabajadores)==0:
        print("No hay trabajadores registrado")
    else:
        total_cts=0
        mayor_cts=0
        nombre_mayor=""
        #recorremos a la lista de trabajadores y extraemos sus datos
        print("Nombre\t\tSueldo\t\tMeses\t\tAsignacion\t\tCTS")
        for t in trabajadores:
            cts_t=calcularCTS(t)
            print(f"{t["nombre"]}\t\t{t["sueldo"]}\t\t{t["meses"]}\t\t{t["asignacion"]}\t\t{cts_t:.2f}")
            total_cts+=cts_t
            if cts_t>mayor_cts:
                mayor_cts=cts_t
                nombre_mayor=t["nombre"]
        print(f"\nTotal CTS acumulado: S/. {total_cts:.2f}")
        print(f"Trabajador con mayor CTS {nombre_mayor}")


def main():
    trabajadores=[]
    menu=("[1] Agregar Trabajador","[2] Mostrar reporte CTS","[3] Salir")
    while True:
        print("=== MENÉ CTS ===")
        for opcion in menu:
            print(opcion)
        op=input("Seleccione una opción: ")
        match op:
            case "1":
                agregarTrabajador(trabajadores)
            case "2":
                mostrarReporte(trabajadores)
            case "3":
                print("FIN DEL PROGRAMA")
                break
            case _:
                print("Opción invalida")





if __name__=="__main__":
    main()
