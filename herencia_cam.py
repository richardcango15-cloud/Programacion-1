###Programa que permite abrir la camara y elegir un filtro: OpenCv
### class padre
import cv2 
class Camara:
    def __init__(self,nombre_ventana):
        self.nombre_ventana=nombre_ventana
    #filtro padre recibe una foto
    def procesar(self,imagen):
        return imagen

    #metodo que abre camara y muestra el video
    def iniciar(self):
        #enceder camara
        camara= cv2.VideoCapture(0)
        #si la camara no enciende mostramos lo siguiente
        if not camara.isOpened:
            print("No se pudo abrir la camara")
            return

        # le decimos al usuario como salir del programa
        print("Haz clic en la ventana y precion Q para salir")

        #Repetir sin parar hasta seleccionar filtro

        while True:
            ## tomamos una foto se lee y dice si funciona o no
            se_leyo, imagen=camara.read()
            #si no se pudo tomar la foto
            if not se_leyo:
                break #salimos del sitio
            #aplicamos el filtro a cada clase hija
            imagen_final=self.procesar(imagen)
            #mostrar la foto en la ventana
            cv2.imshow(self.nombre_ventana, imagen_final)
            # si el usuario presiono la tecla Q significa que salio
            if cv2.waitKey(1) ==ord("Q"):
                #salimos del sitio
                break
        #apagar la camara
        camara.release()
        #cerrar la ventana
        cv2.destroyAllWindows()


#clae hija, que hereda todo de camara

class CamaraEspejo(Camara):
    #sobreescribe el filtro de lpadre
    def procesar(self, imagen):
        return cv2.filp(imagen,1)

class CamaraGris(Camara):
    def procesar(self, imagen):
        return cv2.cvtColor(imagen, cv2.COLOR_BAYER_BG2BGR)



#MENU DEL PROGRAMA

print("1. Normal: ")
print("2. Espejo: ")
print("3. ByN: ")
print("4. Detector de rostro: ")
opcion= input("Elige un numero: ")

if opcion =="2":
    camara_ejegida=CamaraEspejo("espejo")
elif opcion =="3":
    camara_ejegida=CamaraGris("ByN")
else:
    camara_ejegida=Camara("Normal")
camara_ejegida.iniciar()

#Revisar detector de rostros en OpenCV