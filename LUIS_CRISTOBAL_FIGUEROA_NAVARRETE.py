playlist= []

def menu_Playlist ():
    print ("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar canción")
    print("2. Buscar canción")
    print("3. Eliminar canción")
    print("4. Actualizar favoritas")
    print("5. Mostrar canciones")
    print("6. Salir")

def elegir_Opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Elige una opcion: "))
            if opcion <1 or opcion > 6:
                print ("opcion invalida")
        except ValueError:
            print("Debe ingresar un numero")
    return opcion
opcion = elegir_Opcion

def validar_Nombre(nombre):
    if nombre.strip() == "":
        return False
    return True

def validar_Duracion(duracion):
    if duracion > 0:
        return True
    return False

def  validar_reproducciones(reproducciones):
    if reproducciones >= 0:
        return True
    return False

def agregar_Cancion (playlist):
    nombre = input("Ingrese el nombre de la cancion: ").strip()
    if validar_Nombre(nombre) == False:
        print("Nombre invalido, vuelve a intentarlo")
        return
    try:
        duracion = int(input("ingresa la duracion de tu cancion: "))
        if validar_Duracion == False:
            print("La duracion debe ser mayor a 0")
            return
    except ValueError:
        print("Solo debe ingresar numeros")
        return

    try:
        reproducciones = int(input("Ingresa la cantidad de reproducciones de la cancion: "))
        if validar_reproducciones == False:
            print("las reproducciones deben ser 0 o mayor a 0")
    except ValueError:
        print("Solo se deben ingresar numeros")

    canciones = {"Nombre": nombre,
                 "Duracion": duracion,
                 "reproducciones": reproducciones,
                 "Favorita":False}
    playlist.append(canciones)
    print("Cancion agregada exitosamente")

def buscar_Cancion(playlist, nombre):
    for index, cancion in enumerate(playlist):
        if cancion ["nombre"]== nombre:
            print("la cancion ocupa la posicion", index + 1)
            return index
    print ("la cancion", nombre, "no se encuentra en la playlist")

def eliminar_Cancion(playlist):
    nombre = input("ingrese el nombre de la cancion que desea borrar: ")

    indice = buscar_Cancion(playlist, nombre)

    if indice != -1:
        playlist.pop(indice)
        print ("la cancion", nombre, "fue borrada con exito")
    else:
        print("La canción", nombre, "no se encuentra registrada")

def actualizar_Populares(playlist):
    for canciones in playlist:
        if canciones ["reproducciones"] > 100:
            canciones ["Popular"] = True
        else:
            canciones["Popular"] = False

def mostrar_Canciones(playlist):
    actualizar_Populares(playlist)
    if len(playlist) == 0:
        print("No hay canciones en la playlist")
    else:
           
            for cancion in playlist:
                print("=== LISTA DE CANCIONES ===")
    
              
                print("Nombre:", cancion["nombre"])
                print("Duración (min):", cancion["minutos"])
                print("Descargas:", cancion["descargas"])
    
                if cancion["popular"]:
                    print("ESTADO: Canción Favorita")
                else:
                    print("ESTADO: No Favorita")
    
                print("--------------------------------------------")



opcion = 0


while opcion != 6:

    
    menu_Playlist()

    opcion = elegir_Opcion()

    match opcion:

        case 1:
            
            agregar_Cancion(playlist)

        case 2:
            nombre = input("Ingrese el nombre de la canción: ")
            buscar_Cancion(playlist)

        case 3:

            eliminar_Cancion(playlist)

        case 4:
            actualizar_Populares(playlist)
        case 5:

            mostrar_Canciones(playlist)

        case 6:

            print("Gracias por usar el gestor de playlist. ¡Hasta luego!")

        