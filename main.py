import os, sys

def limpiar():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def mostrar_menu():
    opciones = [
        "1. Ingrese nombre del archivo",
        "2. Procesar datos",
        "3. Ver resultados en pantalla",
        "4. Generar archivo de salida",
        "5. Salir"
    ]

    limpiar()
    
    print("=" * 34)
    print(f"||{'MENU'.center(30)}||")
    
    for opcion in opciones:
        print(f"||{'-' * 30}||")
        print(f"||{opcion.center(30)}||")
    
    print("=" * 34, '\n')

def procesar_opcion_1():
    while True:
        archivo_1 = input("Ingrese el archivo de precios: ").lower()
        archivo_2 = input("Ingrese el archivo de ventas: ").lower()

        # Verificar si 'archivo_1' tiene palabras de precios
        es_precio = False
        for palabra in ["precio", "precios"]:
            if palabra in archivo_1:
                es_precio = True
                break
        
        # Verificar si 'archivo_2' tiene palabras de ventas
        es_venta = False
        for palabra in ["venta", "ventas"]:
            if palabra in archivo_2:
                es_venta = True
                break
        
        if es_precio and es_venta:
            print("Correcto")

            if os.path.isfile(archivo_1) and os.path.isfile(archivo_2):
                limpiar()
                mostrar_menu()
                print(f"Archivos '{archivo_1}' y '{archivo_2}' registrados correctamente.\n")
                return archivo_1, archivo_2
            else:
                archivos_no_existen = []
                if not os.path.isfile(archivo_1):
                    archivos_no_existen.append(archivo_1)
                if not os.path.isfile(archivo_2):
                    archivos_no_existen.append(archivo_2)
                
                print(f"Error, los siguientes archivos no existen: {', '.join(archivos_no_existen)}")
                print("Intente de nuevo.\n")
                continue
        else:
            print("Coloque bien los archivos")
            continue

def procesar_opcion_2(archivo_1, archivo_2):
    if archivo_1 and archivo_2:
        print(f"Procesando datos de '{archivo_1}' y '{archivo_2}'...")

        def ventasTotales():
            pass
        
        def ventasTotalesProducto():
            pass
        
        def ventasTotalesDiarias() -> list:
            precios_natacion = open(archivo_1, 'r')
            ventas_natacion = open(archivo_2, 'r')
            total_diario: float = 0
            precios = []
            ventas_diarias = []

            dias = ventas_natacion.readlines()
            dias.pop(0)

            # OBTIENE PRECIOS POR PRODUCTO
            for e in precios_natacion.readlines():
                precio = e.split(',')
                precios.append(float(precio[-1]))

            ventas_natacion.seek(0, 0) # RESETEA LA POSICION DEL APUNTADOR
            codigos = ventas_natacion.readline().split(',')
            codigos.pop(0)

            # CALCULA EL TOTAL DE VENTAS POR DIA
            for dia in dias:
                total_diario = 0
                ventas = dia.split(',') # CREA ARRAY CON VENTAS POR PRODUCTO
                fecha = ventas.pop(0) # GUARDA LA FECHA Y LA ELIMINA DEL ARRAY ANTERIOR

                for p in range(0, len(ventas)):
                    total_diario += int(ventas[p]) * precios[p]

                ventas_diarias.append(f'{fecha}    {total_diario:.2f}')

            # print(ventas_diarias)
            return ventas_diarias
            
        def ventasTotalesMensuales():
            pass
        
        def ventasMensualesProducto():
            pass
        
        def productoMasVendido():
            pass
        
        def productoMenosVendido():
            pass
        
        def histograma():
            pass
        
        ventas_totales = ventasTotales()
        ventas_totales_producto = ventasTotalesProducto()
        ventas_totales_diarias = ventasTotalesDiarias()
        ventas_totales_mensuales = ventasTotalesMensuales()
        ventas_mensuales_producto = ventasMensualesProducto()
        producto_mas_vendido = productoMasVendido()
        producto_menos_vendido = productoMenosVendido()
        histograma_ = histograma()

        datos_procesados = f"Datos procesados de {archivo_1} y {archivo_2}"
        print("Datos procesados correctamente.\n")
        return datos_procesados
    else:
        print("Error: Primero debe ingresar los archivos (opción 1).")
        return None

def procesar_opcion_3(datos_procesados):
    if datos_procesados:
        print("=" * 70)
        print("RESULTADOS DEL PROCESAMIENTO".center(70))
        print("=" * 70)
        print(datos_procesados)
        print("=" * 70, '\n')
    else:
        print("Error: Primero debe procesar los datos (opción 2).\n")

def procesar_opcion_4(archivo_1, archivo_2):
    pass

def acceso():
    archivo_1 = None
    archivo_2 = None
    primera_vez = True
    datos_procesados = None
    
    while True:
        if primera_vez:
            mostrar_menu()
            primera_vez = False
            
        opcion = input("Seleccione una opción: ")

        match opcion:
            case '1':
                archivo_1, archivo_2 = procesar_opcion_1()
                datos_procesados = None  # Resetear datos al ingresar nuevos archivos
                
            case '2':
                if archivo_1 and archivo_2:
                    datos_procesados = procesar_opcion_2(archivo_1, archivo_2)
                else:
                    print("Error: Primero debe ingresar los archivos (opción 1).\n")
                    
            case '3':
                procesar_opcion_3(datos_procesados)
                
            case '4':
                procesar_opcion_4(archivo_1, archivo_2, datos_procesados)
                
            case '5':
                print("¡Hasta luego!")
                limpiar()
                sys.exit()

            case _:
                limpiar()
                mostrar_menu()
                print("Opción inválida, por favor intente de nuevo.\n")

if __name__ == "__main__":
    acceso()