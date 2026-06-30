import funciones

def Inicio_Programa () :
    
    print ("Hola, bienvenido ")
    print("Introduzca una de las siguientes opciones: ")
    print("1. Listar productos \n 2. Agregar producto \n 3. Buscar producto por nombre \n 4. Modificar stock" \
    "\n 5. Eliminar producto \n 6. Mostrar productos por categoría \n 7. Mostrar estadísticas" \
    "\n 8. Exportar reporte CSV \n 9. Guardar y salir \n")


def Manejo_de_opciones(Opcion):
    
    productos = funciones.cargar_productos()

    match Opcion:
        case 0:
            print("No existe opción 0, introduzca un dato válido")        
        
        case 1:
            funciones.listar_productos(productos)
            
            while True:
                Decision = input ("Aprete V para volver: ")
                match Decision:
                    case "V" | "v":
                        break
                    case __:
                        print("Dato erroneo")

        case 2:
            funciones.agregar_productos(productos)

        case 3:
            funciones.buscar_producto(productos)
            while True:
                Decision = input ("Aprete V para volver: ")
                match Decision:
                    case "V" | "v":
                        break
                    case __:
                        print("Dato erroneo")

        case 4:
            funciones.modificar_stock(productos)

        case 5:
            funciones.borrar_producto(productos)

        case 6:
            funciones.Mostrar_productos_x_categoria(productos)
            while True:
                Decision = input ("Aprete V para volver: ")
                match Decision:
                    case "V" | "v":
                        break
                    case __:
                        print("Dato erroneo")

        case 7:
            print("Mostrar estadísticas")

        case 8:
            print("Exportar reporte CSV")

        case 9:
            print("Hasta luego")

        case __:
            print("Dato no válido")
            