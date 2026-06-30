import json

def cargar_productos ():
    archivo_productos = open ('productos.json', 'r')
    Productos = json.load (archivo_productos)
    archivo_productos.close()
    return Productos

def listar_productos (productos):
    for x in productos:
        print("-" * 40)
        print ("ID", x ["id"])
        print ("Nombre", x ["nombre"])
        print ("Categoria", x ["categoria"])
        print ("Precio", x ["precio"])
        print ("Stock", x ["stock"])

def agregar_productos (productos):
        producto = {}
        permiso = 1

        id = int(input("ID: "))

        for x in productos:
            if x["id"] == id:
                print("Este producto ya existe.")
                permiso = 0
                break
            
        if permiso == 1:            
            producto["id"] = id
            producto["nombre"] = input("Nombre: ")
            producto["categoria"] = input("Categoria: ")
            producto["precio"] = float(input("Precio: " ))
            producto["stock"] = int(input("Stock: "))
            productos.append(producto)
            json.dump (productos, open ('productos.json', 'w'))

        
def buscar_producto (productos):
     nombre_producto_a_buscar = input("Introduzca el nombre del producto que quiere encontrar: ")
      
     for x in productos:
          if x["nombre"].lower() == nombre_producto_a_buscar.lower():
            print ("ID", x ["id"])
            print ("Nombre", x ["nombre"])
            print ("Categoria", x ["categoria"])
            print ("Precio", x ["precio"])
            print ("Stock", x ["stock"])
     

def modificar_stock (productos):
    id = int(input("Introduzca el id del producto al que le quiere modificar el stock: "))
    for x in productos:
        if x["id"] == id:
            nuevo_stock = int(input("Nuevo stock: "))
            x["stock"] = nuevo_stock
            break
    
    json.dump (productos, open ('productos.json', 'w'))

def borrar_producto (productos):
    
    id = int(input("Introduzca el id del producto al que quiera borrar: "))
    for x in productos:
        if x["id"] == id:
            productos.remove(x)
            json.dump (productos, open ('productos.json', 'w'))
            break

def Mostrar_productos_x_categoria (productos):
    
    categoria = input("Introduzca la categoria que busca: ")

    for x in productos:
        if x["categoria"].lower() == categoria.lower():
            print(x["nombre"])
