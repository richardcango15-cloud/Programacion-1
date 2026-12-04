# #crear clases dentro de Py

class Persona:
    def __init__(self,nombre, edad, nacionalidad, direccion, cedula):
        self.nombre=nombre
        self.edad=edad
        self.nacionalidad=nacionalidad
        self.direccion=direccion
        self.cedula=cedula
    def mostrar_datos(self):
        print(f"nombre:[self.nombre]")
        print(f"edad:[self.edad]")
        print(f"nacionalidad:[self.nacionalidad]")
        print(f"direccion:[self.direccion]")
        print(f"cedula:[self.cedula]")

    def actualizar_direccion(self,nueva_direccion):
        self.direccion=nueva_direccion
    def validar_cedula(self):
        if len(self.cedula) ==10 and self.cedula.isdigit():
            print("formato correcto")
        else:
            print("formato incorrecto")

# persona1= Persona("Carlos",20 ,"Ecuatoriana","direccion")
# persona1.mostrar_datos()
# persona1.validar_cedula()
# print("**********")
# persona1.actualizar_direccion("Daule")

###ingreso por teclado

nombre=input("Ingrese Nombre:")
edad=input("Ingrese Edad:")
cedula=input("Ingrese Cedula:")
correo=input("Ingrese Correo:")
direccion=input("Ingrese Direccion:")

persona1=Persona(nombre,edad,cedula,correo,direccion)
persona1.mostrar_datos()