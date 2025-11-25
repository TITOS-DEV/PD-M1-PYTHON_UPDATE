#This file is the system's main file

#Here I import the other files which contain the system functions
from services import *

#Now I open a while loop so that the system plays until the user decides to exit
while True:
    #This section displays the initial menu to the user
    print("="*42)
    print("Sistema Integral de Gestión de Inventario.")
    print("="*42)
    print("MENU DEL SISTEMA")
    print("1.GESTION DEL INVENTARIO")
    print("2.REGISTRO Y CONSULTA DE VENTAS")
    print("3.MODULO DE REPORTES")
    print("4.SALIR")
    print("="*40)
    #This line validates that the user's choice is correct
    try:
        option = int(input("Ingrese la opcion a la que desea ingresar: "))
        #Here it is validated if the user chooses the option
        if option < 0 or option >= 5:
            print("La opcion debe ser un numero entre el 1-4, ingrese la opcion nuevamente")
            continue
        #If the user selects option one, it will open the product menu.
        if option == 1:
            print("="*42)
            print("MENU DE GESTION DEL INVENTARIO")
            print("="*42)
            print("1.Registrar producto.")
            print("2.Consultar producto por ID")
            print("3.Actualizar producto por ID")
            print("4.Eliminar producto pro ID")
            print("5.Salir")
            #This line validates that the user's choice is correct
            try:
                #Here it is validated if the user chooses the option
                sub_option = int(input("Ingrese la opcion a la que desea ingresar: "))
                if sub_option < 0 or sub_option >= 6:
                    print("La opcion debe ser un numero entre el 1-5, ingrese la opcion nuevamente")
                    continue
                #If the user chooses sub-option one, they will enter the product registration function.
                if sub_option == 1:
                    agg_product()
                #If the user selects option number 2, they will access the function to search for a product by its ID.
                elif sub_option == 2:
                    search_product()
                #If the user selects option number 3, they will access the function to update any product by its ID.
                elif sub_option == 3:
                    update_product()
                #If the user selects option number 4, they will access the function to delete a product by its ID.
                elif sub_option == 4:
                    delete_product()
                #If the user selects option number 5, they will exit the inventory management menu.
                elif sub_option == 5:
                    continue
            except ValueError:
                print("La opcion debe ser un numero entero")
        #If the user enters option number 2 of the main menu, they will be able to access the sales menu.
        elif option == 2:
            print("="*42)
            print("MENU DE VENTAS")
            print("="*42)
            print("1.Registrar venta.")
            print("2.Listar las ventas")
            print("3.Validar cantidad disponible por producto")
            print("4.Salir")
            #This line validates that the user's choice is correct
            try:
                #Here it is validated if the user chooses the option
                sub_option = int(input("Ingrese la opcion a la quedesea ingresar: "))
                if sub_option < 0 or sub_option >= 4:
                    print("La opcion debe ser un numero entre el 1-3, ingrese la opcion nuevamente")
                    continue
                #If the user selects option number 1, they will access the function to register a sale.
                if sub_option == 1:
                    register_sales()
                #If the user selects option number 2, they will access the function to view all listed sales.
                elif sub_option == 2:
                    show_sales()
                #If the user selects option number 3, they will access the function to view all products and their available quantity.
                elif sub_option == 3:
                    quantity_by_product()
                #If the user selects option number 4, they will exit the inventory management menu.
                elif sub_option == 4:
                    break
            except ValueError:
                print("La opcion debe ser un numero entero")
        #If the user enters option number 3 of the main menu, they will be able to access the reports menu.
        elif option == 3:
            print("="*42)
            print("MENU DE REPORTES")
            print("="*42)
            print("1.TOP 3 productos mas vendidos")
            print("2.Reporte de ventas totales")
            print("3.Calcular ingreso neto bruto")
            print("4.Salir")
            #This line validates that the user's choice is correct
            try:
                #Here it is validated if the user chooses the option
                sub_option = int(input("Ingrese la opcion a la quedesea ingresar: "))
                #If the user selects option 1, they will be able to see the function to view the top 3 best-selling products.
                if sub_option == 1:
                    show_top3()
                #If the user selects option 2, they will be able to see the sales report.
                elif sub_option == 2:
                    report_sales()
                #If the user selects option 3, they will be able to see the net income.
                elif sub_option == 3:
                    income()
                #If the user selects option number 4, they will exit the inventory management menu.
                elif sub_option == 4:
                    break
            except ValueError:
                print("La opcion debe ser un numero entero")
        #If the user selects option number 4, will be exit to the system
        elif option == 4:
            print("Saliendo del sistmemaaaa.....")
            break
    except ValueError:
        print("La opcion debe ser un numero entero")





