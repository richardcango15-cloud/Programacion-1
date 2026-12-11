####Programa que permite abrir la camara y elegir un filtro, OpenCv
#Clase Padre
import cv2
class Camara:
    def __init__(self,nombre_ventana):
        self.nombre_ventana=nombre_ventana
    #Filtro Padre recibe una foto
    def procesar(self,imagen):
        return imagen

    #Metodo que abre la camara y muestra el video
    def iniciar(self):
        #Encendemos la camara
        camara= cv2.VideoCapture(0)
        #Si la no enciende mostramos lo siguiente
        if not camara.isOpened():
            print("No se pudo abrir la cámara")
            return

        #Le decimos al usuario como salir del programa
        print("Haz clic en la ventana y presiona q  para salir")

        #Repetir sin parar hasta seleccionar el filtro

        while True:
            #Tomamos una foto se lee y dice si funciona o no
            se_leyo, imagen=camara.read()
            #Si no se pudo tomar la foto
            if not se_leyo:
                break #Salimos del ciclo
            #Aplicamos el filtro a cada clase hija
            imagen_final= self.procesar(imagen)
            #Mostrar la foto en la ventana
            cv2.imshow(self.nombre_ventana, imagen_final)
            # si el usuario presionó la tecla q...
            if cv2.waitKey(1) == ord("q"):
                #Salimos del ciclo
                break
        #Apagar la camara
        camara.release()
        #Cerrar la ventana
        cv2.destroyAllWindows()



#Clase hija, que hereda todo de camara

class CamaraEspejo(Camara):
    #Sobrescribe el filtro del padre
    def procesar(self, imagen):
        return cv2.flip(imagen,1)
    
class CamaraGris(Camara):
    def procesar(self, imagen):
        return cv2.cvtColor(imagen, cv2.COLOR_BAYER_BGR2GRAY) 

class CamaraBordes(CamaraGris):
    def procesar(self,imagen):
        imagen_gris=super().procesar(imagen)
        bordes= cv2.Canny(imagen_gris,20,50)
        return cv2.bitwise_not(bordes) #cv2.Canny(imagen, umbral minimo,umbral maximo)


class CamaraRostros(Camara):
    def __init__(self, nombre_ventana):
        super().__init__(nombre_ventana)
        # nombre_archivo
        nombre_archivo="haarcascade_frontalface_default.xml" # nombre del archivo es de OpenCV y contiene un modelo entrenado pa
        archivo_modelo= cv2.data.haarcascades+ nombre_archivo
        self.detector= cv2.CascadeClassifier(archivo_modelo)

    #Sobrescribir el metodo del filtro
    def procesar(self, imagen):
        imagen_gris= cv2.cvtColor(imagen,cv2.COLOR_BGR2GRAY)#TRABAJA CON los cambios de luminosidad de imagen
        rostros= self.detector.detectMultiScale(imagen_gris) # Busca los rostros


        #recorremos cada rostro encontrado
        for(x,y ,ancho,alto) in rostros:
            esquina_inicio=(x,y)
            esquina_final=(x+ancho, y+alto)
            #color verde (Opencv usa azul, verde y rojo)
            verde=(0,255,0) #rojo(0,0,255) azul(255,0,0)
            #Grosor de la linea
            grosor=2
            cv2.rectangle(imagen,esquina_inicio,esquina_final,verde,grosor)


        return super().procesar(imagen)



#MENU DEL PROGRAMA
# 
print("1. Normal") 
print("2 Espejo")
print("3 Blanco y Negro")
print("4 Bordes ")
print("5 Detector de rostros")
opcion= input("Elije un filtro:")

if opcion =="2":
    camara_elejida=CamaraEspejo("Espejo")
elif opcion =="3":
    camara_elejida=CamaraGris("Blanco y negro")
else:
    camara_elejida=Camara("Normal")   
camara_elejida.iniciar()

#Revisar detector de rostros en OpenCV