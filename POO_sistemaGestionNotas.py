class Curso:
    def __init__(self,nombre,nota):
        self.nombre=nombre
        self.nota=nota
    def __str__(self):
        return f"{self.nombre}: {self.nota}"

class Estudiante:
    def __init__(self,codigo,nombre):
        self.codigo=codigo
        self.nombre=nombre
        self.cursos=[] #Lista de objetos curso
    
    def agregarCurso(self,curso):
        #control de curso duplicado
        duplicado=False
        for c in self.cursos:
            if c.nombre==curso.nombre:
                duplicado=True
                break
        if duplicado:
            print(f"El curso {curso.nombre} ya se encuentra registrado.")
        else:
            self.cursos.append(curso)
            print(f"Curso {curso.nombre} ha sido agregado")
    def insertarCursoEnPosicion(self,curso,posicion):
        if posicion>=0 and posicion<=len(self.cursos):
            #Evitamos la duplicidad del curso a agregar
            duplicado=False
            for c in self.cursos:
                if c.nombre==curso.nombre:
                    duplicado=True
                    break
            if duplicado:
                print(f"El curso {curso.nombre} ya se encuentra registrado.")
            else:
                self.cursos.insert(posicion,curso)
                print(f"Curso {curso.nombre} ha sido agregado en la posición {posicion}")
        else:
            print("Posición fuera del rango")
    def eliminarCurso(self,nombre):
        for c in self.cursos:
            if c.nombre==nombre:
                self.cursos.remove(c)
                print(f"Curso {nombre} ha sido eliminado.")
                return True
        print("El curso no ha sido encontrado")
    
    def listarCursos(self):
        if len(self.cursos)==0:
            print(f"{self.nombre} no tiene cursos registrados")
            return
        print(f"\nCódigo {self.codigo}\t{self.nombre}")
        print("-"*40)
        for c in self.cursos:
            print(f"\t{c}")
        print("-"*40)
        print(f"\tPromedio Simple    = {self.promedioSimple():.2f}")
        print(f"\tPromedio Ponderado = {self.promedioPonderado():.2f}")
        print("="*40)

    def promedioSimple(self):
        if len(self.cursos)==0:
            print(f"{self.nombre} no tiene cursos registrados")
            return
        suma = 0
        for c in self.cursos:
            suma = suma + c.nota    
        return suma/len(self.cursos)
    def promedioPonderado(self):
        creditos={"Álgebra":4,"Cálculo":5,"Programación":4}
        totalNotas=0
        totalCreditos=0
        for c in self.cursos:
            if c.nombre in creditos:
                totalNotas += c.nota*creditos[c.nombre]
                totalCreditos += creditos[c.nombre]
        return totalNotas/totalCreditos
    

def menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Crear estudiante")
    print("2. Añadir curso a estudiante")
    print("3. Insertar curso en posición")
    print("4. Eliminar curso de un estudiante")
    print("5. Listar cursos de un estudiante")
    print("6. Salir")
    print("7. Listar todos")
    return int(input("Seleccione una opción: "))

def obtenerEstudiante(estudiantes,codigo):
    if codigo in estudiantes:
        return estudiantes[codigo]
    print("Estudiante no encontrado")
    return None


def validarNota():
    while True:
        try:
            nota=float(input("Ingrese una nota [0-20]: "))
            if nota>=0 and nota<=20:
                return nota
            else:
                print("Nota nota no valida")
        except ValueError:
            print("Debe ingresar un valor numérico")

def main():
    #Creamos un diccionario para el codigo y el objeto estudiante  {codigo:Estudiante}
    estudiantes={}
    #estudiantes["E001"] = Estudiante("E001","Luis Vives")
    while True:
        try:
            opcion=menu()
            match(opcion):
                case 1:
                    codigo=input("Ingrese el código del estudiante: ").strip()
                    if codigo in estudiantes:
                        print("ya existe un estudiante con ese código")
                        continue
                    nombre=input("Ingrese el nombre del estudiante: ").strip()
                    estudiantes[codigo]=Estudiante(codigo,nombre) #{"E001":(E001,Luis Vives),}
                    print(f" Estudiante registado")
                case 2:
                    if len(estudiantes)==0:
                        print("No existen estudiantes")
                        continue
                    codigo=input("Ingrese el código del estudiante: ").strip()
                    est=obtenerEstudiante(estudiantes,codigo)
                    if est is None:
                        print("No existe el estudiante")
                        continue
                    nombre_Curso=input("Ingrese el nombre de curso: ")
                    nota=validarNota()
                    curso=Curso(nombre_Curso,nota)
                    est.agregarCurso(curso)
                case 3:
                    if len(estudiantes)==0:
                        print("No existen estudiantes")
                        continue
                    codigo=input("Ingrese el código del estudiante: ").strip()
                    est=obtenerEstudiante(estudiantes,codigo)
                    if est is None:
                        print("No existe el estudiante")
                        continue
                    nombre_Curso=input("Ingrese el nombre de curso: ")
                    nota=validarNota()
                    curso=Curso(nombre_Curso,nota)
                    try:
                        posicion=int(input(f"Ingrese la posicion de 0 a {len(estudiantes)}: "))
                    except ValueError:
                        print("Debe ingresar un valor numérico entero")
                        continue
                    est.insertarCursoEnPosicion(curso,posicion)
                case 4:
                    if len(estudiantes)==0:
                        print("No existen estudiantes")
                        continue
                    codigo=input("Ingrese el código del estudiante: ").strip()
                    est=obtenerEstudiante(estudiantes,codigo)
                    if est is None:
                        print("No existe el estudiante")
                        continue
                    nombre_Curso=input("Ingrese el nombre de curso a eliminar: ")
                    est.eliminarCurso(nombre_Curso)
                case 5:
                    if len(estudiantes)==0:
                        print("No existen estudiantes")
                        continue
                    codigo=input("Ingrese el código del estudiante: ").strip()
                    est=obtenerEstudiante(estudiantes,codigo)
                    if est is None:
                        print("No existe el estudiante")
                        continue
                    est.listarCursos()
                case 6:
                    print("FIN DEL PROGRAMA")
                    break
                case 7:
                    if len(estudiantes)==0:
                        print("No existen estudiantes")
                        continue
                    for est in estudiantes.values():
                        est.listarCursos()
                case _:
                    print("Opción fuera del rango permitido")
        except ValueError:
            print("Debe ingresar un valor numérico como opción")

if __name__=="__main__":
    main()
