###Herencia
class Persona:
    def __init__(self, nombre, cedula):
        self.nombre=nombre
        self.cedula=cedula
    def mostrar_datoss(self):
        print(self.nombre)
        print(self.cedula)

class Estudiante(Persona): ### aqui le indico q es la clase hijo o herencia
    def __init__(self, nombre, cedula,carrera):
        super().__init__(nombre, cedula)
        self.carrera=carrera          #agrego el atributo de la clase hija

    def estudiar(self):
        print(f"[self.nombre] estudia [self.carrera]")
    def mostrar_datoss(self):           #esat fuincion esta sobre escribiendo la funcion de la class padre
        super().mostrar_datoss()
        print(self.carrera)
estudiante=Estudiante("Carlos","1150964335", "Sistemas")
#estudiante.mostrar_datoss()
estudiante.estudiar()
estudiante.mostrar_datoss()