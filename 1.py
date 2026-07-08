#git config --global user.email "dani.gonzalezb@duocuc.cl"

#git config --global user.name "danigonzalezb-wq"
def menu_principal():
 print("*** MENU PRINCIPAL ***")
 print("1. Stock marca.")
 print("2. Búsqueda por precio.")
 print("3. Actualizar precio.")
 print("4. Salir.")

def op_menu():
    
    try:
        op = int(input("Ingrese opción: "))
        if 1 <= op <= 4:
            return op
        else:
            print("Debe seleccionar una opción válida")
            return 0
    except ValueError:
        print("Debe seleccionar una opción válida")
        return 0
 
    
def Stock_marca(marca, dicc_stock, dicc_productos):
   total = 0
   for marca, stock in productos.items():
        
        if marca[1].lower() == productos.lower():
            total += marca[stock][1] 
            print(f"El total de unidades disponibles es: {total}")

def Busqueda_por_precio():
    resultados = []
    for marca, datos_productos in productos.items():
        precio = datos_productos[0]
        unidades = datos_productos[1]
        
        if precio_min <= precio <= precio_max and unidades > 0:
            modelo = [marca][0]
            resultados.append(f"{marca}--{modelo}")
            
    if len(resultados) > 0:
        resultados.sort()
        print(f"Los arreglos encontrados son: {resultados}")
    else:
        print("No hay arreglos en ese rango de precios.")

def busqueda_precio(precio_min, precio_max):
   print("hola")

def Actualizar_precio(modelo, p):
   print("hola")

productos = {'8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
    '2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
    'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
    'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
    'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
    '123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
    '342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
    'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'],
}

stock = {'8475HD': [387990,10], '2175HD': [327990,4], 'JjfFHD': [424990,1],
    'fgdxFHD': [664990,21], '123FHD': [290890,32], '342FHD': [444990,7],
    'GF75HD': [749990,2], 'UWU131HD': [349990,1], 'FS1230HD': [249990,0],
}


while True:
    menu_principal
    op=op_menu

    if op==1:
       marca=input("Ingresa la marca del producto").strip().lower()
       Stock_marca
       
    elif op==2:
       Busqueda_por_precio
       precio_min=int(input("Ingrese el rango de precio minimo: "))
       precio_max=int(input("Ingrese el ango de precio maximo: "))
    elif op==3:
       Actualizar_precio
    elif op==4:
       print("Programa finalizado.")
    else:
       print("Debe seleccionar una opción válida!!”")
 