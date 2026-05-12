# ---------------------------------------------------
# 1 - CREATE
# ---------------------------------------------------

# 1.1 Y 1.2 DEFINIR ARREGLOS DE INFORMACION

game_name = [
    {
        "name": "I1",
        "genre": "SHOOTER",
        "price": 22.25,
        "yearOld": 18,
        "console": "PS4",
        "active": True
    }
]

# 1.3 - ESTABLECIMIENTO DEL LIMITE DE REGISTROS

limit_regs = int(input("¿Cuántos juegos desea agregar?: "))

for ciclo in range(limit_regs):

    print(f"\n--- Ingreso de juego #{ciclo + 1} ---")

    # INGRESO DE DATOS
    new_gameName = input("Ingrese un nuevo juego: ")
    new_genre = input("Ingrese género del juego: ")
    new_price = float(input("Ingrese precio del juego: "))
    new_YO = int(input("Ingrese años de edad: "))
    new_console = input("Ingrese la consola de juegos: ")

    # 1.4 VALIDACIÓN DE DATOS
    if new_price < 125 or new_price > 750:
        print("Precio de artículo no aplica...")
    else:

        # 1.5 Y 1.6 INGRESO DE APENDICES
        game_name.append({
            "name": new_gameName,
            "genre": new_genre,
            "price": new_price,
            "yearOld": new_YO,
            "console": new_console,
            "active": True
        })

        print("Datos guardados exitosamente...")


# ---------------------------------------------------
# 2 - READ - MUESTREO DE PRUEBA
# ---------------------------------------------------

print("\nLISTA DE JUEGOS:\n")

# Muestreo de datos usando estructura
for reg_position in game_name:

    position = game_name.index(reg_position)

    print("\nPosicion de registro:", position)
    print("Nombre de juego:", reg_position["name"])
    print("Genero del juego:", reg_position["genre"])
    print("Precio del juego:", reg_position["price"])
    print("Años de edad:", reg_position["yearOld"])
    print("Consola:", reg_position["console"])
    print("Activo:", reg_position["active"])
    print()

# Muestreo completo del arreglo
print(game_name)


# ---------------------------------------------------
# 3 - SEARCH - BUSQUEDAS
# ---------------------------------------------------

print("\nBusqueda de registros:")

search_name = input("Ingrese el nombre del juego a buscar: ")

flag = False

# Dinámico a la cantidad de registros ingresados
for lenght_game_game in range(len(game_name)):

    if game_name[lenght_game_game]["name"] == search_name:

        print("Nombre encontrado - mostrando resultados...")

        flag = True

        print(game_name[lenght_game_game])

# Margen de error
if flag == False:
    print("Nombre no encontrado")


# ---------------------------------------------------
# 4 - UPDATE - ACTUALIZACION DE REGISTROS COMPLETOS
# ---------------------------------------------------

print("\nActualización de datos\n")

update_game = input("Ingrese el nombre del juego a modificar: ")

flag_update = False

for position in range(len(game_name)):

    if game_name[position]["name"] == update_game:

        flag_update = True

        print("Registro encontrado...")
        print(game_name[position])

        # Reemplazo de datos
        replace_gameName = input("Ingrese el nombre del juego a reemplazar: ")
        replace_genre = input("Ingrese el género del juego a reemplazar: ")
        replace_price = float(input("Ingrese precio del juego a reemplazar: "))
        replace_YO = int(input("Ingrese la edad mínima del juego a reemplazar: "))
        replace_console = input("Ingrese la consola del juego a reemplazar: ")

        # Actualización de posiciones en el arreglo
        game_name[position]["name"] = replace_gameName
        game_name[position]["genre"] = replace_genre
        game_name[position]["price"] = replace_price
        game_name[position]["yearOld"] = replace_YO
        game_name[position]["console"] = replace_console

        print("Registro actualizado correctamente")

# Caso de error
if flag_update == False:
    print("Registro no encontrado")


# ---------------------------------------------------
# 5 - DELETE LOGICA - ELIMINAR REGISTROS
# ---------------------------------------------------

print("\nEliminacion de registros logicamente\n")

delete_game = input("Ingrese el nombre del juego a eliminar: ")

delete_flag = False

for position in range(len(game_name)):

    if game_name[position]["name"] == delete_game:

        delete_flag = True

        print("Registro encontrado...")

        # Eliminación lógica
        game_name[position]["active"] = False

        print("Registro eliminado correctamente...")

# Error en caso de no encontrar registro
if delete_flag == False:
    print("Registro no se encuentra")


# ---------------------------------------------------
# MOSTRAR DATOS FINALES
# ---------------------------------------------------

print("\nLista final de datos\n")

for reg_position in game_name:
    print(reg_position)