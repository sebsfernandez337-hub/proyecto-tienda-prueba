
pila_arreglo = []

def hacer_ajustes():
    print("digite la opción que desee: ")
    while True:
        opcion_tomada = int( input("1. Hacer arreglo" \
            "2. deshacer arreglo"\
            "3. salir del menu"))
        if opcion_tomada == 1 :
            arreglo_diseño = input("digite el nuevo ajuste por hacer: ")  
            pila_arreglo.append(arreglo_diseño)  
        elif opcion_tomada == 2:
            if len(pila_arreglo) == 0:
                print("No hay nada que deshacer")
            else:
                pila_arreglo.pop()        
        elif opcion_tomada == 3: 
           print("fue un placer ayudarte...")
           break
        else: 
            print("Opcion no valida solo se vale el 1 o el 2")
hacer_ajustes()
#-----------------------------------------------------------------------------------
#colas

from collections import deque

cola_banco= deque()


def hacer_fila():
    print("digite la opción que desee: ")
    while True:
        opcion_tomada = int( input("1. poner nuevo nombre en la fila" \
            "2. atender persona en la fila"\
            "3. salir del menu"))
        if opcion_tomada == 1 :
            nuevo_usuario = input("digite el nombre ajuste de la persona en la fila: ")  
            cola_banco.append(nuevo_usuario)  
        elif opcion_tomada == 2:
            if len(cola_banco) == 0:
                print("No hay personas en la fila")
            else:
                persona_atendida = cola_banco.popleft()
                print(f"Atendiendo a: {persona_atendida}")      
        elif opcion_tomada == 3: 
           print("fue un placer ayudarte...")
           break
        else: 
            print("Opcion no valida solo se vale el 1 o el 2")
hacer_fila()

#------------------------------------------------------------------------------------------------------

class Nodo: 
    def __init__(self, nombre):
        self.nombre = nombre
        self.hijo = []
       

    def agregar_hijo(self,hijo):
        self.hijo.append(hijo)

raiz = Nodo("Documentos")
fotos = Nodo("Fotos")
trabajos = Nodo("Trabajos")
archivo1 = Nodo("vacaciones.jpg")
archivo2 = Nodo("ensayo.docx")

raiz.agregar_hijo(fotos)
raiz.agregar_hijo(trabajos)
fotos.agregar_hijo(archivo1)
trabajos.agregar_hijo(archivo2)

for p in raiz.hijo:
    print(p.nombre)
    for h in p.hijo:
        print("   ", h.nombre)

    