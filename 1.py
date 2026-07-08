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
 
    
def Stock_marca(marca, stock, productos):
   total = 0
   for marca, stock in productos.items():
        
        if marca[1].lower() == productos.lower():
            total += marca[stock][1] 
            print(f"El total de unidades disponibles es: {total}")

def Busqueda_por_precio(precio_min, precio_max, productos,stock):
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


def Actualizar_precio(modelo,nuevo_precio, stock):
   
    if Busqueda_por_precio(modelo, stock):
        # Buscamos la clave real que coincida en mayúsculas
        for clave in modelo.keys():
            if clave.upper() == modelo.upper():
                modelo[clave][0] = nuevo_precio
                return True
    return False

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
def main():
    while True:
        menu_principal
        op=op_menu()

        if op==1:
            marca=input("Ingresa la marca del producto").strip().lower()
            Stock_marca()    
        elif op==2:
            
            while True:
                try:
                    precio_min = int(input("Ingrese precio mínimo: "))
                    precio_max = int(input("Ingrese precio máximo: "))
                    if precio_min >= 0 and precio_max >= 0 and precio_min <= precio_max:
                        break
                    else:
                        print("Valores inválidos (asegúrese que min <= max y sean positivos).")
                except ValueError:
                    print("Debe ingresar valores enteros")
            
            Busqueda_por_precio(precio_min, precio_max, productos, stock)
        elif op==3:
             procesar_actualizacion = True
             while procesar_actualizacion:
                marca = input("Ingrese marca del producto: ")
                try:
                    nuevo_p = int(input("Ingrese nuevo precio: "))
                    if nuevo_p > 0:
                        if Actualizar_precio(marca, nuevo_p, productos):
                            print("Precio actualizado!!")
                        else:
                            print("El modelo no existe!!")
                    else:
                        print("El precio debe ser un entero positivo.")
                except ValueError:
                    print("Debe ingresar un valor entero para el precio.")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ")
                if resp.lower() != 's':
                    procesar_actualizacion = False
        elif op==4:
            print("Programa finalizado.")
        else:
            print("Debe seleccionar una opción válida!!")


if __name__ == "__main__":
            main()
            