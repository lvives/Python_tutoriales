def agregarTrabajador(listaTrabajadores,anios_validos):
    while True:
        nombre=input("Ingrese nombre del trabajor: ")
        if nombre.strip()!="":
            break
        else:
            print("El nombre del trabajador no debe ser vacio")
    while True:
        try:
            ingreso=float(input("Ingrese su sueldo historio (S/): "))
            if ingreso>0:
                break
            else:
                print("El ingreso debe ser positivo")
        except ValueError:
            print("Debe ingresar un valor entero o decimal")
    while True:
        try:
            anio=int(input("Ingrese su año de ingreso: "))
            if anio in anios_validos:
                break
            else: 
                print("Año fuera del rango permitido")
        except ValueError:
            print("Debe ingresar un valor numérico")
    while True:
        try: 
            inflacion=float(input("Ingrese el valor de la inflación: "))
            if inflacion>0:
                break
            else:
                print("Debe ingresar un valor positivo")
        except ValueError:
            print("Debe ingresar un valor numérico")
    #guardamos los datos en un diccionario
    trabajador={"nombre":nombre,"ingreso":ingreso,"anio":anio,"inflacion":inflacion}
    listaTrabajadores.append(trabajador)
    print(f"Trabajador {nombre} agregado correctament.\n")

def calcularAjuste(listaTrabajadores):
    for t in listaTrabajadores: 
        t["ajustado"]=t["ingreso"]*(1+(t["inflacion"]/100))

def mostrarReporte(listaTrabajadores):
    total=0
    mayor={"nombre":"","ajustado":0}
    print("=== REPORTE DE INGRESOS AJUSTADOS ===")
    print("\nNombre\t\tIngreso\t\tAño\t\tInflacion\t\tAjustado")
    for t in listaTrabajadores:
        print(f"{t["nombre"]}\t\t{t["ingreso"]}\t\t{t["anio"]}\t\t{t["inflacion"]}\t\t{t["ajustado"]:.2f}")
        total+=t["ajustado"]
        if t["ajustado"]>mayor["ajustado"]:
            mayor={"nombre":t["nombre"],"ajustado":t["ajustado"]}
    
    print("="*45)
    print(f"Total ajustado acumulado:S/. {total:.2f}")
    print(f"Mayor ingreso ajutado: {mayor["nombre"]} S/. {mayor['ajustado']:.2f}")
    print("="*45)

def main():
    anios_validos=(2020,2021,2022)
    listaTrabajadores=[]
    while True:
        try: 
            print("\n===MENÚ PRINCIPAL===")
            print("[1] Agregar trabajador")
            print("[2] Calcular reajuste")
            print("[3] Mostrar Reporte")
            print("[4] Salir")
            opcion=int(input("Seleccione una opción: "))
            match opcion:
                case 1:
                    agregarTrabajador(listaTrabajadores,anios_validos)
                case 2: 
                    calcularAjuste(listaTrabajadores)
                case 3:
                    mostrarReporte(listaTrabajadores)
                case 4:
                    print("FIN DEL PROGRAMA")
                    break
                case _:
                    print("Opción no valida")
        except ValueError:
            print("Debe ingresar un valor numérico")


if __name__=="__main__":
    main()
