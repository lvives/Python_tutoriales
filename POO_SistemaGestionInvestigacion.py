class Investigador:
    def __init__(self,nombre,especialidad,horas):
        self.nombre=nombre
        self.especialidad=especialidad
        self.horas=horas #horas>0
    def __str__(self): #print(investigador)
        return f"{self.nombre}\t{self.especialidad}\t{self.horas}"

class Proyecto:
    def __init__(self,codigo,nombre,lider):
        self.codigo=codigo
        self.nombre=nombre
        self.lider=lider
        self.investigadores=[] # lista de objetos de tipo investigador
    def agregarInvestigador(self,investigador):
        self.investigadores.append(investigador)
    def agregarInvestigadorEnPosicion(self,investigador,pos):
        if pos>=0 and pos<=len(self.investigadores):
            self.investigadores.insert(pos,investigador)
        else:
            print("No se puede agregar al investigador, posicion incorrecta")
    def eliminarInvestigadorPorName(self,nombre):
        encontrado=0
        for i,investigador in enumerate(self.investigadores):
            if investigador.nombre.lower()== nombre.lower():
                self.investigadores.pop(i)
                print(f"Investigador eliminado correctamente del proyecto {self.nombre}")
                encontrado=1
                break
        if encontrado==0:
            print("Investigador no encontrado en el proyecto")
    def horasTotalesP(self):
        total=0
        for i in range(len(self.investigadores)):
            total+=self.investigadores[i].horas
        return total
    
    def imprimirDatosP(self):
        print(f"\tCódigo: {self.codigo}")
        print(f"\tNombre: {self.nombre}")
        print(f"\tLíder: {self.lider}")
        print(f"\tInvestigadores")
        if len(self.investigadores)==0:
            print("\t\tSin Investigadores")
        else:
            for i,investigador in enumerate(self.investigadores):
                print(f"\t\t[{i}]  {investigador}")
    
class Facultad:
    def __init__(self,nombre):
        self.nombre=nombre
        self.proyectos=[] #lista de objetos de tipo proyecto
    def agregarProyecto(self,proyecto):
        #evitar duplicado de codigos por proyecto en una misma facultad
        resp=0
        for i in range(len(self.proyectos)):
            if self.proyectos[i].codigo==proyecto.codigo:
                print("Ya existe un proyecto con ese código en esta Facultad")
                resp=-1
                break
        if resp==0:
            self.proyectos.append(proyecto)

    def obtenerProyectoPorCodigo(self,codigo):
        for i in range(len(self.proyectos)):
            if self.proyectos[i].codigo==codigo:
                return self.proyectos[i]
        return None #vacio o sin datos
    
    def horasTotalesF(self):
        total=0
        for proyecto in self.proyectos:
            total+=proyecto.horasTotalesP()
        return total


class SistemaGestionInvestigacion:
    def __init__(self):
        self.facultades={} #diccionario de facultades 
        #{NombreFacultad:"Ingeniería",listaProyectos[nombreProyecto,listaInvestigadores[]]}
    def registrarProyecto(self,nombreFacultad,codigoProyecto,nombre,lider):
        #Verificar si la facultad existe según el nombre
        if nombreFacultad not in self.facultades:
            self.facultades[nombreFacultad]=Facultad(nombreFacultad)
        proy=Proyecto(codigoProyecto,nombre,lider)
        self.facultades[nombreFacultad].agregarProyecto(proy)
        
    def insertarInvestigadorEnPosicion(self,codigoProyecto,nombreInv,especialidad,horas,pos):
        fac,proy=self.buscarProyectoEnFacultad(codigoProyecto)
        if proy is None:
            print("Proyecto no encontrado")
        else:
            inv=Investigador(nombreInv,especialidad,horas)
            proy.agregarInvestigadorEnPosicion(inv,pos)

    def buscarProyectoEnFacultad(self,codigoProyecto):
        for nombre in self.facultades:
            fac=self.facultades[nombre]
            proy=fac.obtenerProyectoPorCodigo(codigoProyecto)
            if proy is not None:
                return fac, proy
        return None,None
    def eliminarInvestigadorPorNombre(self,codigoProyecto,nombreInv):
        fac,proy=self.buscarProyectoEnFacultad(codigoProyecto)
        if proy is None:
            print("Proyecto no encontrado")
        else:
            proy.eliminarInvestigadorPorName(nombreInv)
    def buscarProyecto(self,codigoProyecto):
        fac,proy=self.buscarProyectoEnFacultad(codigoProyecto)
        if proy is None:
            print("Proyecto no encontrado")
        else:
            proy.imprimirDatosP()
    def horasTotalesGlobales(self):
        total=0
        for nombre in self.facultades:
            total+=self.facultades[nombre].horasTotalesF()
        return total
    def cargarDatos(self):
        self.registrarProyecto("Ingeniería", "PR01", "IA en Telemedicina", "Dra. Ramos")
        self.registrarProyecto("Ingeniería", "PR02", "Robótica Médica", "Dr. Vega")
        self.registrarProyecto("Ciencias",   "PR03", "Física Médica",   "Dra. Valdez")
        #Agregar investadores en PR01
        self.insertarInvestigadorEnPosicion("PR01", "Ana",  "ML", 12, 0)
        self.insertarInvestigadorEnPosicion("PR01", "Luis", "NLP", 10, 1)
        #agregar investigadores en PR02
        self.insertarInvestigadorEnPosicion("PR02", "José", "Control", 8, 0)
    def mostrarResumen(self):
        if len(self.facultades)==0:
            print("No hay facultades registradas")
            return
        for nombre in self.facultades:
            fac=self.facultades[nombre]
            print(f"\tFACULTAD: {fac.nombre}")
            if len(fac.proyectos)==0:
                print("\t (Sin proyectos)")
            else:
                for i in range(len(fac.proyectos)):
                    p=fac.proyectos[i]
                    print(f"- Proyecto {i}: {p.codigo} | {p.nombre} | Líder: {p.lider} | Horas: {p.horasTotalesP()}")

def main():
    sistema=SistemaGestionInvestigacion()
    sistema.cargarDatos()
    menu=(
        "1. Registrar proyecto en una facultad",
        "2. Insertar investigador en posición",
        "3. Buscar proyecto por código y mostrar detalle",
        "4. Eliminar investigador por nombre",
        "5. Calcular horas totales (global)",
        "6. Mostrar resumen",
        "7. Salir"
    )
    while True:
        print("\n === MENÚ PROYECTOS ===")
        for item in menu:
            print(item)
        op=input("Seleccione una opcion: ")
        match(op):
            case "1":
                fac=input("nombre de la facultad: ")
                codigo=input("Código del proyecto: ")
                nombre=input("Nombre del proyecto: ")
                lider=input("Líder del proyecto: ")
                try: 
                    sistema.registrarProyecto(fac,codigo,nombre,lider)
                    print("Proyecto registrado")
                except ValueError:
                    print("Error, proyecto no registrado")
            case "2":
                codigo=input("Código del proyecto: ")
                nombre=input("Nombre del investigador: ")
                esp=input("Especialidad: ")
                while True:
                    try:
                        horas=int(input("horas asignadas: "))
                        if horas>0:
                            break
                        else:
                            print("Las noras no pueden ser negativas")
                    except ValueError:
                        print("Ingrese un valor numérico")
                while True:
                    try:
                        pos=int(input("Ingrese la posicion : "))
                        if pos>=0:
                            break
                        else:
                            print("La posición no pueden ser negativas")
                    except ValueError:
                        print("Ingrese un valor numérico")
                
                try:
                    sistema.insertarInvestigadorEnPosicion(codigo,nombre,esp,horas,pos)
                    print("Investigador insertado correctamente")
                except ValueError:
                    print("Error, investigador no agregado")
            case "3":
                codigo=input("Ingrese codigo del proyecto a buscar: ")
                sistema.buscarProyecto(codigo)
            case "4":
                codigo=input("Codigo del proyecto: ")
                nombre=input("Nombre del investigador a eliminar: ")
                sistema.eliminarInvestigadorPorNombre(codigo,nombre)
            case "5":
                print(f"Horas totales del Sistema de gestion de Investigación: {sistema.horasTotalesGlobales()}")
            case "6":
                sistema.mostrarResumen()
            case "7":
                print("FIN DEL PROGRAMA")
                break
            case _:
                print("Opción inválida")


if __name__=="__main__":
    main()

