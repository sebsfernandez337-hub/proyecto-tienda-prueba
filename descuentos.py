class producto_tienda:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def info(self):
        return f"{self.nombre}: ${self.precio}, stock: {self.cantidad}"

class producto_perecedero (producto_tienda):
    def __init__(self, nombre, precio, cantidad, fecha_vencimiento):
        super().__init__(nombre, precio, cantidad)   # llama al __init__ del padre
        self.fecha_vencimiento = fecha_vencimiento
    def info(self):
        return f"{self.nombre}: ${self.precio}, vence: {self.fecha_vencimiento}"

p1 = producto_tienda ("suavitel", 3000, 1234)
p2 = producto_tienda ("Jabon rey", 2500, 4321)
p3 = producto_tienda ("clorox", 3500, 2124)
p4 = producto_tienda ("fabuloso", 4000, 3210)
p5 = producto_perecedero ("jamon", 3500, 2000, "03/09/2027")
p6 = producto_perecedero ("galletas", 2300, 3000, "05/12/2028")

lista_productos = []
lista_productos.append(p1)
lista_productos.append(p2)
lista_productos.append(p3)
lista_productos.append(p4)
lista_productos.append(p5)
lista_productos.append(p6)
for p in lista_productos:
    print(p.info())  

def valor_total(lista):
    total = 0
    for p in lista:
        a = p.precio * p.cantidad 
        total = total + a
    return total
print(valor_total(lista_productos))

def venta_productos(lista, nombre_producto, cantidad_vender):
    for p in lista:
        if p.nombre == nombre_producto:
            print("Acabas de seleccionar un producto")
            if cantidad_vender > p.cantidad:
                print("no hay suficiente stock")
            
            else:
                print("venta realizada")
                p.cantidad = p.cantidad - cantidad_vender

def aplicar_descuentos(total):
    if total < 30000:
        total = total - (total * 0.20)
    elif total < 50000:
        total = total - (total * 0.30)
    elif total < 100000:
        total = total - (total * 0.50)
    else:
       total = total - (total * 0.60)  
    return total

venta_productos(lista_productos, "clorox", 4)

total_compra = valor_total(lista_productos)

total_con_descuento = aplicar_descuentos(total_compra)

print(valor_total(lista_productos))
print(total_con_descuento)