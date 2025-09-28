import datetime
import tabulate
fecha_hoy = datetime.date.today()
reservaciones = {
}
clientes = {
    "C1": {"apellidos":"Otero", "nombre":"Sergio"},
    "C2": {"apellidos":"Bolaños", "nombre":"Diego"},
    "C3": {"apellidos":"Martinez", "nombre":"Miniflame"},
    "C4": {"apellidos":"Murillo", "nombre":"Yuplix"},
    "C5": {"apellidos":"Martinez", "nombre":"Jose"},
    "C6": {"apellidos":"Vazquez", "nombre":"pempeke"}
}
salas = {
    "S1": {"nombre":"Sala 1","cupo":10 ,"turnos":{1:"Matutino",2:"Vespertino",3:"Nocturno"}},
    "S2": {"nombre":"Sala 2","cupo":5,"turnos":{1:"Matutino",2:"Vespertino",3:"Nocturno"}},
    "S3": {"nombre":"Sala 3","cupo":20,"turnos":{1:"Matutino",2:"Vespertino",3:"Nocturno"}},
    "S4": {"nombre":"Sala 4","cupo":25,"turnos":{1:"Matutino",2:"Vespertino",3:"Nocturno"}},
    "S5": {"nombre":"Sala 5","cupo":15,"turnos":{1:"Matutino",2:"Vespertino",3:"Nocturno"}},
    "S6": {"nombre":"Sala 6","cupo":30,"turnos":{1:"Matutino",2:"Vespertino",3:"Nocturno"}}
}
salas_reservadas = {
}
fechas_nombres_salas = {
} 
tabla_consultar = []
tabla_editar = []
tabla_reservaciones = []
tabla_salas = []
folios_validos = []
folio_cliente = 7
folio_sala = 7
Folio_reservacion = 1

def mostrar_menu():
    print("\n===== SISTEMA DE RESERVAS DE COWORKING =====")
    print("1. Registrar reservación de una sala")
    print("2. Editar nombre del evento")
    print("3. Consultar reservaciones por fecha")
    print("4. Registrar nuevo cliente")
    print("5. Registrar nueva sala")
    print("6. Salir")
    print("============================================")

def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("Opción 1: Registrar reservación de una sala")
            Registrar_reservacion_sala()

        elif opcion == "2":
            print("Opción 2: Editar nombre del evento")
            editar_evento()

        elif opcion == "3":
            print("Opción 3: Consultar reservaciones por fecha")
            consultar_reservaciones_fecha()

        elif opcion == "4":
            print("Opción 4: Registrar nuevo cliente")
            registrar_cliente()

        elif opcion == "5":
            print("Opción 5: Registrar nueva sala")
            registrar_sala()

        elif opcion == "6":
            print("Saliendo del sistema... ¡Hasta pronto!")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

def registrar_cliente():
    global folio_cliente  

    nombre = input("Ingrese el nombre del cliente: ").strip()
    apellidos = input("Ingrese los apellidos del cliente: ").strip()

    if not nombre or not apellidos:
        print("Nombre y apellidos no pueden estar vacíos.")
        return

    clave = f"C{folio_cliente}"  
    clientes[clave] = {
        "nombre": nombre,
        "apellidos": apellidos
    }
    folio_cliente += 1

    print(f"Cliente registrado con clave {clave}")

def registrar_sala():
    global folio_sala  

    nombre_sala = input("Ingrese el nombre de la sala: ").strip()
    try:
        cupo = int(input("Ingrese el cupo de la sala: "))
    except ValueError:
        print("El cupo debe ser un número entero.")
        return

    if not nombre_sala or cupo <= 0:
        print("El nombre no puede estar vacío y el cupo debe ser mayor que 0.")
        return

    clave = f"S{folio_sala}"  
    salas[clave] = {
        "nombre": nombre_sala,
        "cupo": cupo,
        "turnos": {
            1:"matutino",
            2:"vespertino",
            3:"nocturno"
        } 
    }
    folio_sala += 1

    print(f"Sala registrada con clave {clave}")

def Registrar_reservacion_sala():

    global Folio_reservacion
    
    print("estos son los clientes registrados\n")
    alfabeticamente = sorted(clientes.items(), key=lambda item: item[1]["apellidos"])
    tabla_reservaciones = [[clave, datos["nombre"], datos["apellidos"]] for clave, datos in alfabeticamente]

    
    
    while True:
        print(tabulate.tabulate(tabla_reservaciones,headers=["Clave","Nombres","Apellidos"]))
        cliente_reservacion = (input(f"Inserte la clave del cliente de quien sera la reservacion \n")).strip().upper()
        if cliente_reservacion in clientes:
            tabla_salas = [
                [clave, info["nombre"], info["cupo"], info["turnos"].get(1,""), info["turnos"].get(2,""), info["turnos"].get(3,"")] for clave, info in salas.items()]
            while True:
                print("estas son las salas disponibles y sus turnos disponibles\n"
                    f"{tabulate.tabulate(tabla_salas, headers=["Clave", "Nombre", "Cupo","Turno 1","Turno 2","Turno 3"])}")
                clave_sala = input("Escriba la clave de la sala deseada \n").strip().upper()
                if clave_sala in salas:
                    try:
                        turno = int(input("escriba el numero del turno disponible que quiere \n"))
                    except ValueError:
                        print("debe ingresar un numero valido")
                        break   
                    if turno in salas[clave_sala]["turnos"]:          
                        Nombre_evento = str(input("Ingrese nombre al evento \n")).strip()
                        while True: 
                            if Nombre_evento != "":
                                try:
                                    fecha_considerada = input("para que dia necesita la reservacion tiene que ser 2 dias en adeltante la reservacion(dd/mm/aaaa) \n").strip()
                                    fecha_reservacion = datetime.datetime.strptime(fecha_considerada, "%d/%m/%Y").date()
                                except ValueError:
                                    print("Formato de fecha inválido. Use dd/mm/aaaa.")
                                    return
                                fecha_hoy_mas_dias = fecha_hoy + datetime.timedelta(days=2)
                                if fecha_reservacion >= fecha_hoy_mas_dias:
                                    reservaciones[Folio_reservacion] = {
                                    "Nombre_evento" : Nombre_evento,
                                    "fecha_reservacion" : fecha_reservacion,
                                    "cliente" : cliente_reservacion,
                                    "sala reservada": salas[clave_sala]["nombre"],
                                    "turno": salas[clave_sala]["turnos"][turno],
                                    "cupo": salas[clave_sala]["cupo"]
                                    }
                                    fechas_nombres_salas[fecha_considerada] = {Nombre_evento}
                                    del salas[clave_sala]["turnos"][turno]
                                    tabla_reservaciones.clear()
                                    print(f"su reservacion esta hecha\n"
                                        f"Evento: {Nombre_evento}\n"
                                        f"fecha: {fecha_reservacion}\n"
                                        f"cliente: {cliente_reservacion}\n"
                                        f"sala reservada: {reservaciones[Folio_reservacion]['sala reservada']}\n"
                                        f"sala reservada: {reservaciones[Folio_reservacion]['turno']}\n"
                                        f"Folio:{Folio_reservacion}")
                                    Folio_reservacion += 1 
                                    return
                                else:
                                    print("no sera hecha debido a que tiene que ser 2 dias despues")
                            else:
                                print("El nombre del evento no debe dejarse vacio ni debe estar formado por solo espacios")
                                return          
                    else:
                        print("esa no es un numero de alguno de nuestros turnos se le regresara al menu")
                        return  
                else:
                    print("Esa no es una clave valida")
                    break                
        else:
            regresar = input("¿Esa clave no esta en nuestros registros de cliente desea elegir otra? S/N ").strip().upper()
            if regresar == "S":
                continue
            elif regresar =="N":
                return   

def consultar_reservaciones_fecha():
    if not reservaciones:
        print("No hay reservaciones registradas.")
        return
    print(f"En estas fechas hay reservaciones")
    for fecha in fechas_nombres_salas:
        print(fecha)
    try:
        fecha_str = input("Ingrese la fecha a consultar (dd/mm/aaaa): ").strip()
        fecha_consulta = datetime.datetime.strptime(fecha_str, "%d/%m/%Y").date()
    except ValueError:
        print("Formato de fecha inválido. Use dd/mm/aaaa.")
        return
    for folio, datos in reservaciones.items():
        if datos["fecha_reservacion"] == fecha_consulta:
            clave_cliente = datos["cliente"]
            cliente_info = clientes.get(clave_cliente, {"nombre": "?", "apellidos": "?"})
            sala_info = datos["sala reservada"]
            Cupo = datos["cupo"]
            tabla_consultar.append([
                folio,
                datos["Nombre_evento"],
                f"{cliente_info['apellidos']} {cliente_info['nombre']}",
                sala_info,
                Cupo,
                datos["fecha_reservacion"]
            ])
    if tabla_consultar:
        print("\n--- Reservaciones para la fecha", fecha_consulta, "---")
        print(tabulate.tabulate(
            tabla_consultar,
            headers=["Folio", "Evento", "Cliente", "Sala", "Cupo", "Fecha"]
        ))
        tabla_consultar.clear()
    else:
        print("No hay reservaciones para esa fecha.")

def editar_evento():
    if not reservaciones:
        print("No hay reservaciones registradas.")
        return

    try:
        fecha_inicio_str = input("Ingrese la fecha de inicio del rango (dd/mm/aaaa): ").strip()
        fecha_fin_str = input("Ingrese la fecha de fin del rango (dd/mm/aaaa): ").strip()
        fecha_inicio = datetime.datetime.strptime(fecha_inicio_str, "%d/%m/%Y").date()
        fecha_fin = datetime.datetime.strptime(fecha_fin_str, "%d/%m/%Y").date()
    except ValueError:
        print("Formato de fecha inválido. Use dd/mm/aaaa.")
        return

    for folio, datos in reservaciones.items():
        if fecha_inicio <= datos["fecha_reservacion"] <= fecha_fin:
            clave_cliente = datos["cliente"]
            cliente_info = clientes.get(clave_cliente, {"nombre": "?", "apellidos": "?"})
            sala_info = datos["sala reservada"]
            tabla_editar.append([
                folio,
                datos["Nombre_evento"],
                f"{cliente_info['apellidos']} {cliente_info['nombre']}",
                sala_info,
                datos["cupo"],
                datos["turno"],
                datos["fecha_reservacion"]
            ])
            folios_validos.append(folio)

    if not tabla_editar:
        print("No hay reservaciones en ese rango de fechas.")
        return

    print("\n=== Reservaciones entre", fecha_inicio, "y", fecha_fin, "===")
    print(tabulate.tabulate(
        tabla_editar,
        headers=["Folio", "Evento", "Cliente", "Sala", "Cupo", "Turno", "Fecha"]
    ))
    tabla_editar.clear()

    while True:
        seleccion = input("Ingrese el folio de la reservación que desea editar (o 'X' para cancelar): ").strip()
        if seleccion.upper() == "X":
            print("Operación cancelada.")
            return
        try:
            seleccion = int(seleccion)
        except ValueError:
            print("Debe ingresar un número de folio válido.")
            continue

        if seleccion not in folios_validos:
            print("Ese folio no pertenece al rango mostrado. Intente de nuevo.")
            continue

        nuevo_nombre = input("Ingrese el nuevo nombre del evento: ").strip()
        if not nuevo_nombre:
            print("El nombre no puede estar vacío.")
            continue

        reservaciones[seleccion]["Nombre_evento"] = nuevo_nombre
        print(f"Reservación {seleccion} actualizada con el nuevo nombre: {nuevo_nombre}")
        folios_validos.clear()

        break

main()