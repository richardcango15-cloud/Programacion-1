###class 02/12/2026


#def mostrar_menu():
#    print("1-registrar usuarios")
#    print("2-consultar usuarios")
#    print("3-eliminar usuarios")
#    print("4-salir")

#mostrar_menu()

#def calculara_promedio(nota1, nota2, nota3 ):
#    try:
#        nota1=float(nota1)
#        nota2=float(nota2)
#        nota3=float(nota3)
#        promedio= (nota1+nota2+nota3) /3
#        print(f"promedio: [promedio:.2f]")
#        if promedio >=7:
#            print("aprobado")
#        else:
#            print("reprobado")
#    except ValueError:
#        print("error, las notas deben ser numeros")

#calculara_promedio(8,9,7)
#calculara_promedio(6,"hola",10)

###verificar puertos

#def verificar_puertos(puertos)
#    try:
#        for puerto in puertos:
#
#           puerto=int(puerto)  #== sirve para comparar, = es una asignacion
#            if puerto == 22:
#                print(puerto,"->SSH")
#            elif puerto ==80:
#                print(puerto, "->HTTP")
#            elif puerto ==443:
#                print(puerto, "->HTTPS")
#            elif puerto<0 or puerto >65535:
#                print(puerto,"Puertos privados")
#            else:
#                print(puerto,"->otro puerto")
#    except ValueError:
#        print("Error: puerto debe ser numerico)
#
#verificar_puertos([22,80,443,8080,9000])
#verificar_puertos([22,80,"hola",8080,9000])


# def calcular_total(precio,cantidad):
#     try:
#         precio=floar(precio)
#         cantidad=int(cantidad)
#         sudtotal=precio*cantidad
#         iva=subtotal*0.15
#         total=sudtotal+iva
#         return total
#     except ValueError:
#         return None

# resultado=calcular_total(100,2)

# if resultado is not None:
#     print("total a pagar:",resultado)
# else:
#     print("Error al calcular total")

###retornar multiples valores

def operaciones(numero1,numero2):
    suma=numero1+numero2
    resta=numero1-numero2
    multiplicacion=numero1*numero2

        return suma,resta,multiplicacion

suma