#In this file we can find all the functions of our integrated system

#Now I'm going to create the directory list for each product and add 5 to start, as indicated by the performance test
products = [
    {'id': 1031 ,'name': "Llorona" ,'author': "Gabriel" , 'category': "Teror" , 'price': 3.50 , 'quantity': 12 },
    {'id': 1032 ,'name': "El amor" ,'author': "Rosa " , 'category': "Romance" , 'price': 4.50 , 'quantity': 6 },
    {'id': 1033,'name': "El chavo del 8" ,'author': "Frida " , 'category': "Comedia" , 'price': 2.50 , 'quantity': 24 },
    {'id': 1034 ,'name': "Deadnote" ,'author': "Marta" , 'category': "Accion" , 'price': 5.50 , 'quantity': 32 },
    {'id': 1035 ,'name': "La odisea" ,'author': "Omero" , 'category': "Suspenso" , 'price': 4.50 , 'quantity': 24 }
]

#Now a list of sales dictionaries is created to safeguard them.
sales = [
    {'name': "Marta", 'product': 1033, 'quantity': 3},
    {'name': "Ana", 'product': 1032, 'quantity': 3},
    {'name': "Sodia", 'product': 1034, 'quantity': 3},
    {'name': "Jhojan", 'product': 1035, 'quantity': 3},
]

#This function performs the process of adding a new product to the inventory
def agg_product():
#The user is asked to enter the product ID with its respective validations
    id_product = int(input(f"Ingrese el id del producto a agregar: "))
    for p in products:
        if p['id'] in id_product:
            print("Ya hay un producto regitrado con este id, se ingresara otro producto con este mismo id")
    #We ask the user to enter the product name
    name = input("Ingrese el nombre del producto: ").strip().lower()
    #We also ask that you enter the name of the product's author
    author = input("Ingrese el nombre del autor: ").strip().lower()
    #Now we will ask the user for the product price with its respective validations
    while True:
            try:
                price = float(input(f"Precio de {name}: "))
                if price < 0:
                    print("El precio no puede ser negativo.")
                    continue
                break
            except ValueError:
                print("Precio inválido.")
        #Now, just like with the price, we'll do it with the quantity
    while True:
            try:
                quantity = int(input(f"Cantidad de {name}: "))
                if quantity < 0:
                    print("ERROR: La cantidad no puede ser negativa.")
                    continue
                break
            except ValueError:
                print("ERROR: Cantidad inválida.")
    #In this function section, we will add the product to the product list as a dictionary entry and indicate to the user that the product has already been added to the list
    product = {'id': id_product, 'name': name,'author': author, 'price': price, 'quantity': quantity}
    products.append(product)
    print(f"Producto '{name}' agregado correctamente.")

#In this function, the user will be able to search for products using their ID
def search_product():
    print("="*42)
    print("Bienvenido a la busca de productos por ID")
    print("="*42)
    #The user is asked to enter the ID of the product to search for
    try:
        id_search = int(input("ID producto a buscar: "))
        #Then it iterates until it finds the product with this ID and displays the data for this product
        for p in products:
                if p['id'] == id_search:
                    print(f"Producto encontrado: {p['name']} | Autor: {p['author']} | Precio: {p['price']} | Cantidad: {p['quantity']}")
        #If the product is not found in the list, the user is notified.
    except ValueError:
        print("El producto no fue encontrado")

#In this function, the user will be able to update for products using their ID
def update_product():
    print("="*42)
    print("Bienvenido a la actualizacion de productos por ID")
    print("="*42)
    #The user is asked to enter the id to update
    id_search_update = int(input("Ingrese el ID del producto a actualizar: "))
    #Then we iterate through the product list until we find the ID
    try:
        for p in products:
                if p['id'] == id_search_update:
                    #Then we ask the user to enter the new price and the new quantity
                    p["quantity"] = new_quantity = int(input("Ingrese la cantidad NUEVA: "))
                    p["price"] = new_price = float(input("Ingrese el precio NUEVO: "))
                    #The user is then informed of the new product details.
                    print(f"Producto actualizado:")
                    print(f"Nueva cantidad: {new_quantity}")
                    print(f"Nuevo precio: ${new_price:.2f}")
        #If the product is not on the list, the user is notified.
    except ValueError:
        print("El producto no fu encontrado")

#In this section, the user can delete products by their ID.
def delete_product():
    print("="*42)
    print("Bienvenido a la elminacion de productos por ID")
    print("="*42)
    #The user is asked to enter the ID of the product to be deleted
    try:
        id_search_delete = int(input("Ingrese el ID del prodcuto a eliminar: "))
        #Then we'll iterate over the list until we find the product with that ID.
        for i in products:
            if i['id'] == id_search_delete:
                products.remove(i)
                #We are notifying the user that the product with the id has been deleted
                print(f"Producto {id_search_delete} eliminado del inventario.")
    except ValueError:
        print("EL producto no fue encontrado")

#In this function the user will be register the sale 
def register_sales():
    #The user is asked for the customer's name
    name = input("Ingrese el nombre del cliente: ")
    #And you are also asked for the ID of the product you purchased.
    id_product = int(input("Ingrese el ID del producto vendido: "))
    #Then the quantity is requested with its respective validations
    for f in products:
        if f['id'] == id_product:
            while True:
                    try:
                        quantity = int(input(f"Cantidad de producto: "))
                        if quantity > f['quantity']:
                            print("No se puede hacer la compra ya que no hay la cantidad suficiente")
                            continue
                        if quantity < 0:
                            print("ERROR: La cantidad no puede ser negativa.")
                            continue
                        break
                    except ValueError:
                        print("Cantidad inválida.")
            print(f"Has comprado {quantity} de {f['quantity']}")
    #And upon completion of this sale, it will be added to a list of dictionaries.
    sale = {'name': name, 'product': id_product, 'quantity': quantity}
    sales.append(sale)
    #And the user is notified that this sale was recorded
    print(f"La compra de {name} ha sido registrada")

#In this function, the user will be able to see all listed sales.
def show_sales():
    #If for any reason there are no sales, the user is notified.
    if not sales:  
        print("No hay productos registrados.")
        return
    #And in this section, the user is shown the entire sales list.
    print("=== VENTAS ===")
    for p in sales:
        #A for loop is used to iterate and display each of the dictionaries, that is, each of the sales.
        print(f"La venta de: {p['name']} | Producto: {p['product']} | Cantidad: {p['quantity']}")


#This function displays the quantity of each product
def quantity_by_product():
    print("="*42)
    print("BIENVENIDO A EL STOCK DE CADA PRODUCTO")
    print("="*42)
    #Each product will be iterated, and the user will be shown its quantity and name.
    for j in products:
        print(f"Hay {j['quantity']} canitdades del producto {j['name']}")

#This feature displays the top 3 best-selling products
def show_top3():
    print("="*42)
    print("ESTOS SON LOS 3 PRODCUTOS MAS VENDIDOS")
    print("="*42)
    top_3 = sorted(products.__dict__.items(), key=lambda item: item[6], reverse=True)[:3]
    print(top_3)


def report_sales():
    print("Esta opcion se encuentra en desarrollo.....Pronto disponible")

def income():
    print("Esta opcion se encuentra en desarrollo......Pronto disponible")



