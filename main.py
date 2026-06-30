import inicio

inicio.Inicio_Programa()

while True:
    
    print("Introduzca una de las siguientes opciones: ")
    print("1. Listar productos \n 2. Agregar producto \n 3. Buscar producto por nombre \n 4. Modificar stock" \
    "\n 5. Eliminar producto \n 6. Mostrar productos por categoría \n 7. Mostrar estadísticas" \
    "\n 8. Exportar reporte CSV \n 9. Guardar y salir \n")

    Opcion = int(input("--> "))
    
    inicio.Manejo_de_opciones(Opcion)
    if Opcion == 9:
        break
