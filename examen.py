
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate']
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2]
}

def stock_plataforma(plataforma):
    """
    Opción 1: Recorre los juegos, identifica los de la plataforma (case-insensitive)
    y acumula el stock del inventario. Muestra por pantalla de manera directa.
    """
    total_stock = 0
    plataforma_buscar = plataforma.strip().lower()
    
    for codigo, datos in juegos.items():
        if datos[1].lower() == plataforma_buscar:
            if codigo in inventario:
                total_stock += inventario[codigo][1]
                
    print(f"El total de stock disponibles es: {total_stock}")


def busqueda_precio(p_min, p_max):
    """
    Opción 2: Busca juegos dentro de un rango de precios con stock > 0.
    Muestra los resultados ordenados alfabéticamente por título.
    """
    resultados = []
    
    for codigo, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if p_min <= precio <= p_max and stock > 0:
            if codigo in juegos:
                titulo = juegos[codigo][0]
                resultados.append(f"{titulo}--{codigo}")
                
    if len(resultados) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        resultados.sort()
        print(f"Los juegos encontrados son: {resultados}")
def actualizar_precio(codigo, nuevo_precio):
    """
    Opción 3: Actualiza el precio si el código existe (case-insensitive).
    Retorna True si fue exitoso, False si no.
    """
    codigo_upper = codigo.strip().upper()
    if codigo_upper in inventario:
        inventario[codigo_upper][0] = nuevo_precio
        return True
    return False


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    """
    Opción 4: Inserta el juego en ambos diccionarios tras pasar las validaciones.
    Retorna True si se agregó con éxito, False si ya existía.
    """
    codigo_upper = codigo.strip().upper()
    if codigo_upper in juegos or codigo_upper in inventario:
        return False
        
    mp_bool = True if multiplayer.strip().lower() == 's' else False
    
    juegos[codigo_upper] = [
        titulo.strip(), 
        plataforma.strip(), 
        genero.strip(), 
        clasificacion.strip().upper(), 
        mp_bool, 
        editor.strip()
    ]
    
    inventario[codigo_upper] = [int(precio), int(stock)]
    return True


def eliminar_juego(codigo):
    """
    Opción 5: Elimina un juego de ambos diccionarios (case-insensitive).
    Retorna True si fue exitoso, False si no existía.
    """
    codigo_upper = codigo.strip().upper()
    if codigo_upper in juegos and codigo_upper in inventario:
        del juegos[codigo_upper]
        del inventario[codigo_upper]
        return True
    return False


def validar_codigo(codigo):
    if not codigo or codigo.isspace():
        return False
    # No debe existir ya en los diccionarios
    if codigo.strip().upper() in juegos:
        return False
    return True

def validar_titulo(titulo):
    return bool(titulo and not titulo.isspace())

def validar_plataforma(plataforma):
    return bool(plataforma and not plataforma.isspace())

def validar_genero(genero):
    return bool(genero and not genero.isspace())

def validar_clasificacion(clasificacion):
    return clasificacion.strip().upper() in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer.strip().lower() in ['s', 'n']

def validar_editor(editor):
    return bool(editor and not editor.isspace())

def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False

def validar_stock(stock):
    try:
        val = int(stock)
        return val >= 0
    except ValueError:
        return False

def main():
    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")
        
        opcion = input("Ingrese opción: ").strip()
        
        if opcion == "1":
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(plataforma)
            
        elif opcion == "2":
            while True:
                try:
                    p_min_in = input("Ingrese precio mínimo: ")
            
                    p_min = int(p_min_in)
                    
                    p_max_in = input("Ingrese precio máximo: ")
                    p_max = int(p_max_in)
                
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max)
                        break
                    else:
                        print("Asegúrese de que los precios sean >= 0 y el mínimo sea menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == "3":
            while True:
                cod = input("Ingrese código del juego: ")
                nuevo_p_in = input("Ingrese nuevo precio: ")
                
                try:
                    nuevo_p = int(nuevo_p_in)
                    if nuevo_p > 0:
                        resultado = actualizar_precio(cod, nuevo_p)
                        if resultado:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser un valor entero positivo")
                except ValueError:
                    print("El precio debe ser un valor entero positivo")
                    
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp != 's':
                    break
                    
        elif opcion == "4":
            cod = input("Ingrese código del juego: ")
            if not validar_codigo(cod):
                # Verificamos si el error es porque ya existe o está vacío
                if cod.strip().upper() in juegos:
                    print("El código ya existe")
                else:
                    print("Error en validación de código.")
                continue
                
            tit = input("Ingrese título: ")
            if not validar_titulo(tit):
                print("Error en validación de título.")
                continue
                
            plat = input("Ingrese plataforma: ")
            if not validar_plataforma(plat):
                print("Error en validación de plataforma.")
                continue
                
            gen = input("Ingrese género: ")
            if not validar_genero(gen):
                print("Error en validación de género.")
                continue
                
            clas = input("Ingrese clasificación: ")
            if not validar_clasificacion(clas):
                print("Error en validación de clasificación.")
                continue
                
            mult = input("¿Es multiplayer? (s/n): ")
            if not validar_multiplayer(mult):
                print("Error en validación de multiplayer.")
                continue
                
            edit = input("Ingrese editor: ")
            if not validar_editor(edit):
                print("Error en validación de editor.")
                continue
                
            prc = input("Ingrese precio: ")
            if not validar_precio(prc):
                print("Error en validación de precio.")
                continue
                
            stk = input("Ingrese stock: ")
            if not validar_stock(stk):
                print("Error en validación de stock.")
                continue
                
            exito = agregar_juego(cod, tit, plat, gen, clas, mult, edit, int(prc), int(stk))
            if exito:
                print("Juego agregado")
            else:
                print("El código ya existe")
                
        elif opcion == "5":
            cod = input("Ingrese código del juego que desea eliminar: ")
            if eliminar_juego(cod):
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == "6":
            print("Programa finalizado.")
            break
            
        else:
            print("Debe seleccionar una opción válida")

if __name__ == "__main__":
    main()