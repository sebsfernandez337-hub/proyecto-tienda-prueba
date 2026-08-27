class vehiculo:
    def __init__ (self, marca, modelo, velocidad_maxima):
        self.marca = marca
        self.modelo = modelo
        self.velocidad_maxima = velocidad_maxima

    def describir(self):
        return f"{self.marca}: {self.modelo}, velocidad maxima: {self.velocidad_maxima} km/h"

    def hacer_sonido(self):
        return "sonido generico motor"
    
class moto (vehiculo):
    def __init__ (self, marca, modelo, velocidad_maxima):
        super().__init__(marca, modelo, velocidad_maxima)

    def hacer_sonido(self):
        return "Vrooom, sonido de motor de moto"

class camion (vehiculo):
    def __init__(self,marca,modelo,velocidad_maxima,capacidad_carga):
        super().__init__(marca,modelo,velocidad_maxima)
        self.capacidad_carga = capacidad_carga
    def describir(self):
        return f"{self.marca}: {self.modelo}, velocidad maxima: {self.velocidad_maxima} km/h, capacidad de carga: {self.capacidad_carga} toneladas"
    def hacer_sonido(self):
        return "bocinazo grave de camion"
    
v1 = vehiculo ("BMW","M4 CSL", 307 )
v2 = vehiculo ("Mazda","cx-50 ", 228 )
v3 = vehiculo ("Toyota","rav4", 180 )
v4 = vehiculo ("ford","f-150",  190 )
v5 = moto ("AKT", "NKD 125", 110 )
v6 = moto ("Kawasaki","Ninja H2R ", 400 )
v7 = moto ("Suzuki","Hayabusa", 300 )
v8 = moto ("Ducati","Panigale V4 R ", 305 )
v9 = camion ("Volvo","Volvo Trucks FH16", 100 , 50 )
v10 = camion ("Scania","Scania V8 (R770)", 90 , 60 )
v11 = camion ("Mercedes-Benz","Mercedes-Benz Actros", 90 , 44 )
v12 = camion ("Kenworth","Kenworth T680 / W990 ", 115 , 55 )

lista_vehiculos = []
lista_vehiculos.append(v1)
lista_vehiculos.append(v2)
lista_vehiculos.append(v3)
lista_vehiculos.append(v4)
lista_vehiculos.append(v5)
lista_vehiculos.append(v6)
lista_vehiculos.append(v7)
lista_vehiculos.append(v8)
lista_vehiculos.append(v9)
lista_vehiculos.append(v10)
lista_vehiculos.append(v11)
lista_vehiculos.append(v12)

def muestra_carros():
    for p in lista_vehiculos:
        print (p.describir(), p.hacer_sonido()) 

muestra_carros()