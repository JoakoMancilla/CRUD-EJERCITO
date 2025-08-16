#¡¡LIBRERIAS A INSTALAR ANTES DE EJECUTAR EL PROGRAMA!!
#pip install rich
#pip install termcolor 
#pip install blessed
#pip install beautifulltable


#PARA INICIAR EL PROGRAMA EN LA TERMINAL ESCRIBA 👇
#                                       python principal.py

from beautifultable import BeautifulTable

from termcolor import colored

from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from rich.console import Console
from rich.progress import Progress, TextColumn, BarColumn
from rich.table import Table

from blessed import Terminal

from time import sleep

from os import system
from DAO import DAO
import os

term = Terminal()
console = Console()

d = DAO()

class funciones():
    

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    
    def __init__(self):
        pass

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def menuInicial(self):
        opciones = [
            "Registrar Datos",
            "Listar Datos",
            "Actualizar Datos",
            "Eliminar Datos",
            "Salir"
        ]
        seleccion = 0

        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("""[green]
███████╗     ██╗███████╗██████╗  ██████╗██╗████████╗ ██████╗ 
██╔════╝     ██║██╔════╝██╔══██╗██╔════╝██║╚══██╔══╝██╔═══██╗
█████╗       ██║█████╗  ██████╔╝██║     ██║   ██║   ██║   ██║
██╔══╝  ██   ██║██╔══╝  ██╔══██╗██║     ██║   ██║   ██║   ██║
███████╗╚█████╔╝███████╗██║  ██║╚██████╗██║   ██║   ╚██████╔╝
╚══════╝ ╚════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝   ╚═╝    ╚═════╝ 
[/green]"""), vertical="middle")
                panel = Panel(contenido, title="[white]INTEL_ROOT.v4", title_align="left",border_style="green", width=80, height=10)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------

                # Menú con blessed
                print()  # salto línea para separar
                # Dibujar menú con flecha
                for i, opcion in enumerate(opciones):
                    if i == seleccion:
                        print(colored(f"[>] {opcion}...", "green", attrs=["reverse", "bold"]))
                    else:
                        print(colored(f"[ ]  {opcion}", "green"))

                print(colored(f"\nUse ↑ ↓ para moverse. Enter para seleccionar.", "yellow"))

                with term.cbreak():
                    #Entra en modo cbreak, que permite leer las teclas sin esperar Enter.
                    # key = term.inkey() captura una tecla presionada.
                    key = term.inkey()

                    #Si el usuario presiona ↑ o ↓,
                    # se actualiza el índice seleccion con el operador % para que sea circular (si subes desde la primera opción, vas a la última y viceversa)
                    if key.name == "KEY_UP":
                        seleccion = (seleccion - 1) % len(opciones)
                    elif key.name == "KEY_DOWN":
                        seleccion = (seleccion + 1) % len(opciones)
                    elif key.name == "KEY_ENTER" or key == '\n':

                        if seleccion == 0:
                            # Registrar Datos
                            self.carga_datos()
                            self.registrar()
                        elif seleccion == 1:
                            # Listar Datos
                            self.carga_datos()
                            self.menuListar()
                        elif seleccion == 2:
                            # Actualizar Datos
                            self.carga_datos()
                            self.menuActualizar()
                        elif seleccion == 3:
                            # Eliminar Datos
                            self.eliminar_soldado()
                        elif seleccion == 4:
                            self.menuSalir()

            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}", "red"))
                input(colored("Presione Enter para continuar...", "yellow"))

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def registrar(self):

        #ID
        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="ID", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione 0 y luego ENTER","grey"))
                id = int(input("Digite el ID Del Soldado a Registrar: "))
                if id < 0:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
                elif id == 0:
                    self.menuInicial()
                else:
                    can = d.cantidad_soldados_condicion(id)
                    if can == 0:
                        break
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ALERTA
                        system("cls")
                        contenido = Align.center(Text.from_markup(f"[bold yellow]EL ID {id} YA ESTA REGISTRADO[/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="yellow", width=50, height=3)
                        console.print(panel)
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 

        #Nombre
        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="NOMBRE", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                nom=str(input("Ingrese el Nombre del Soldado: "))
                if len(nom.strip())>2 and len(nom.strip())<=20:
                    break
                elif (len(nom.strip())==0):
                    self.menuInicial()
                else:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    print("El Nombre debe tener entre 2 a 20 caracteres")
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 
        
        #Arma
        while True:
            try:
                system("cls")
                #-----------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="ARMA", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #----------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                arm=str(input("Ingrese el Arma Designada Al Soldado: "))
                if len(arm.strip())>2 and len(arm.strip())<=20:
                    break
                elif (len(arm.strip())==0):
                    self.menuInicial()
                else:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    print(colored("El Arma debe tener entre 2 a 20 caracteres","grey"))
                    print()
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 
        
        #Vehiculo
        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="VEHICULO", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                veh=str(input("Ingrese el Vehiculo Designado Al Soldado: "))
                if len(veh.strip())>2 and len(veh.strip())<=20:
                    break
                elif (len(veh.strip())==0):
                    self.menuInicial()
                else:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    print(colored("El Vehiculo debe tener entre 2 a 20 caracteres","grey"))
                    print()
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 
        
        #Rango
        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="RANGO", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                ran=str(input("Ingrese el Rango Del Soldado: "))
                if len(ran.strip())>2 and len(ran.strip())<=20:
                    break
                elif (len(ran.strip())==0):
                    self.menuInicial()
                else:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    print(colored("El RANGO debe tener entre 2 a 20 caracteres","grey"))
                    print()
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 
        
        #Unidad
        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="UNIDAD", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                uni=str(input("Ingrese La Unidad Designada Al Soldado: "))
                if len(uni.strip())>2 and len(uni.strip())<=20:
                    break
                elif (len(uni.strip())==0):
                    self.menuInicial()
                else:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    print(colored("La UNIDAD debe tener entre 2 a 20 caracteres","grey"))
                    print()
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 
        
        #Estado
        while True:
            try:
                system("cls")
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                panel = Panel(contenido,title="ESTADO", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                print(colored("Para Volver al Menu Presione 0 y luego ENTER","grey"))
                est=int(input("Ingrese La Estado Designada Al Soldado (1.Habilitado | 2.Deshabilitado): "))
                if est == 1:
                    est = True
                    break
                elif est == 2:
                    est = False
                    break
                elif (est == 0):
                    self.menuInicial()
                else:
                    #----------------------------------------------------------------------------------------------------------------------
                    # ERROR
                    system("cls")
                    contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                    panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    print(colored("La Opcion Ingresada Es Invalida Intente Nuevamente","grey"))
                    print()
                    input(colored("Presione Enter...","yellow"))
                    #----------------------------------------------------------------------------------------------------------------------
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}","red"))
                system("pause") 

        datos = {
            "_id": id,
            "identificacion": {
                "nombre": nom
            },
            "operacion": {
                "equipo": {
                "arma": arm,
                "vehiculo": veh
                }
            },
            "registro": {
                "detalle": {
                "servicio": {
                    "rango": ran,
                    "unidad": uni,
                    "estado": est
                        }
                    }
                }
            }
        
        nuevo = d.registrar(datos)
        system("cls")
        #-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------        
        contenido = Align.center(Text.from_markup("[bold green]Routeo inyectado con éxito.[/bold green]"), vertical="middle")
        panel = Panel(contenido, title="CRC-32 validado.", title_align="left",border_style="green", width=50, height=5)
        console.print(panel)
        #-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
        input(colored("Presione Enter...","green"))
        self.menuInicial()

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def menuListar(self):
        opciones = [
            "Listar Por ID",
            "Listar Coindidencias",
            "Listar Todos",
            "Volver al Menu"
        ]
        seleccion = 0

        while True:
            try:
                system("cls")

                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [DESENCRIPTAR REGISTROS][/green]"), vertical="middle")
                panel = Panel(contenido,title="[white]Nivel de Seguridad:[/white] [bold green]CLASIFICADO[/bold green]", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                
                for i, opcion in enumerate(opciones):
                    if i == seleccion:
                        print(colored(f"[>] {opcion}...", "green", attrs=["reverse", "bold"]))
                    else:
                        print(colored(f"[ ]  {opcion}", "green"))

                print(colored(f"\nUse ↑ ↓ para moverse. Enter para seleccionar.", "yellow"))

                with term.cbreak():
                    key = term.inkey()
                    if key.name == "KEY_UP":
                        seleccion = (seleccion - 1) % len(opciones)
                    elif key.name == "KEY_DOWN":
                        seleccion = (seleccion + 1) % len(opciones)
                    elif key.name == "KEY_ENTER" or key == '\n':

                        if seleccion == 0:
                            self.buscar_id()
                        elif seleccion == 1:
                            self.buscar_soldados()
                        elif seleccion == 2:
                            self.listar_todos()
                        elif seleccion == 3:
                            self.menuInicial()

            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}", "red"))
                input(colored("Presione Enter para continuar...", "yellow"))

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def menuActualizar(self):
        opciones = [
            "TODOS",
            "Nombre",
            "Equipo",
            "Servicio",
            "Volver al Menu"
        ]
        seleccion = 0

        while True:
            try:
                system("cls")

                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[green]PROTOCOL: [ACTUALIZAR REGISTROS][/green]"), vertical="middle")
                panel = Panel(contenido,title="[white]Nivel de Seguridad:[/white] [bold green]CLASIFICADO[/bold green]", title_align="left",border_style="green", width=50, height=5)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                
                for i, opcion in enumerate(opciones):
                    if i == seleccion:
                        print(colored(f"[>] {opcion}...", "green", attrs=["reverse", "bold"]))
                    else:
                        print(colored(f"[ ]  {opcion}", "green"))

                print(colored(f"\nUse ↑ ↓ para moverse. Enter para seleccionar.", "yellow"))

                with term.cbreak():
                    key = term.inkey()
                    if key.name == "KEY_UP":
                        seleccion = (seleccion - 1) % len(opciones)
                    elif key.name == "KEY_DOWN":
                        seleccion = (seleccion + 1) % len(opciones)
                    elif key.name == "KEY_ENTER" or key == '\n':

                        if seleccion == 0:
                            self.actualizar_todos()
                        elif seleccion == 1:
                            self.actualizar_nombre()
                        elif seleccion == 2:
                            self.actualizar_equipo()
                        elif seleccion == 3:
                            self.actualizar_servicio()
                        elif seleccion == 4:
                            self.menuInicial()

            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}", "red"))
                input(colored("Presione Enter para continuar...", "yellow"))

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def menuSalir(self):
        opciones = [
            "Si",
            "No"
        ]
        seleccion = 0

        while True:
            try:
                system("cls")

                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                # Imprimir encabezado con RICH
                contenido = Align.center(Text.from_markup("[yellow] ⚠︎ ¡SEGURO QUE DESEA SALIR DEL SISTEMA? ⚠︎ [/yellow]"), vertical="middle")
                panel = Panel(contenido, title="[red]Salir[/red]", title_align="left",border_style="red", width=50, height=3)
                console.print(panel)
                #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                
                for i, opcion in enumerate(opciones):
                    if i == seleccion:
                        print(colored(f"[>] {opcion}...", "red", attrs=["reverse", "bold"]))
                    else:
                        print(colored(f"[ ]  {opcion}", "red"))
                print(colored(f"\nUse ↑ ↓ para moverse. Enter para seleccionar.", "yellow"))
                with term.cbreak():
                    key = term.inkey()
                    if key.name == "KEY_UP":
                        seleccion = (seleccion - 1) % len(opciones)
                    elif key.name == "KEY_DOWN":
                        seleccion = (seleccion + 1) % len(opciones)
                    elif key.name == "KEY_ENTER" or key == '\n':
                        if seleccion == 0:
                            system("cls")
                            os._exit(1)
                        elif seleccion == 1:
                            self.menuInicial()
            except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}", "red"))
                input(colored("Presione Enter para continuar...", "yellow"))

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def carga_datos(self):
        system("cls")
        console.print("[green]Protocolo de Desencriptacion de datos iniciado...[/green]")
        sleep(0.5)

        system("cls")
        console.print("[green]Cargando núcleo del sistema...[/green]")
        sleep(0.2)

        system("cls")
        console.print("[green]Sincronizando dependencias...[/green]")
        sleep(0.25)

        system("cls")
        console.print("[green]Aplicando protocolos de encriptación...[/green]")
        sleep(0.1)

        system("cls")
        console.print("[green]Iniciando Modulo de arranque...[/green]")
        sleep(0.3)

        system("cls")
        with Progress(
            TextColumn("[bold green]Ejecutando...[/bold green]"), # Texto de descripción
            BarColumn(bar_width=50, complete_style="yellow", finished_style="green"), # La barra de progreso
            TextColumn("[bold green][progress.percentage]{task.percentage:>3.0f}%[/bold green]"), # Porcentaje numérico
        ) as progress:
            task = progress.add_task("procesando", total=3) # Añadimos la tarea a la barra

            for _ in range(3): # Iteramos 10 veces para simular el progreso
                sleep(0.1)
                progress.update(task, advance=1) # Avanzamos la barra un paso

        console.print("[green]Desencriptacion completada...[/green]")
        console.print("[bold green]USER:[/bold green][bold]⠠⠚⠕⠁⠟⠥⠊⠝⠀⠠⠍⠁⠝⠉⠊⠇⠇⠁[/bold]")
        sleep(1)

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    def listar_todos(self):
        system("cls")
        can = d.cantidad_soldados()
        if can == 0:
            system("cls")
            contenido = Align.center(Text.from_markup(f"[bold yellow]No hay Elementos para Mostrar[/bold yellow]"), vertical="middle")
            panel = Panel(contenido, title="[red]ERROR: 404[/red]", title_align="left",border_style="yellow", width=50, height=3)
            console.print(panel)
            input(colored("Presione Enter...","yellow"))
            self.menuInicial()
        else:
            res = d.obtener_todos() #<-- 2.- aca retornan los datos (en este caso todos pq se hizo un find sin condicion) de la funcion en DAO
            # Tabla bonita con RICH
            system("cls")
            table = Table(title="[bold green]Datos del Soldado[/bold green]", title_style="bold green", header_style="bold white", border_style="green")

            table.add_column("Campo", style="bold green")
            table.add_column("Valor", style="white")

            for x in res:
                table.add_row("ID", str(x['_id']))
                table.add_row("Nombre", x['identificacion']['nombre'])
                table.add_row("Arma", x['operacion']['equipo']['arma'])
                table.add_row("Vehículo", x['operacion']['equipo']['vehiculo'])
                table.add_row("Rango", x['registro']['detalle']['servicio']['rango'])
                table.add_row("Unidad", x['registro']['detalle']['servicio']['unidad'])
                estado = "Habilitado" if x['registro']['detalle']['servicio']['estado'] else "Deshabilitado"
                table.add_row("Estado", f"[green]{estado}[/green]" if estado == "Habilitado" else f"[red]{estado}[/red]")
                table.add_section()

            console.print(table)
            input(colored("Presione Enter...","green"))
            system("cls")
            self.menuInicial()
            
#---------------------------------------------------------------------------------------------------------------------

    def buscar_soldados(self):
        system("cls")
        contenido = Align.center(Text.from_markup(f"[green]BUSCAR NOMBRE[/green]"), vertical="middle")
        panel = Panel(contenido, title="[green]roo@find[/green]", title_align="left",border_style="green", width=50, height=3)
        console.print(panel)
        nom = input("Digite el Nombre del Soldado Que Desea Buscar: ")
        can = d.cantidad_soldados_buscar(nom) # <-- can recibe el nro retornado desde DAO
        if can == 0:
            #----------------------------------------------------------------------------------------------------------------------
            # ALERTA
            system("cls")
            contenido = Align.center(Text.from_markup(f"[bold yellow]NO HAY DATOS PARA MOSTRAR[/bold yellow]"), vertical="middle")
            panel = Panel(contenido, title="[red]ERROR: 404[/red]", title_align="left",border_style="yellow", width=50, height=3)
            console.print(panel)
            input(colored("Presione Enter...","yellow"))
            #----------------------------------------------------------------------------------------------------------------------
            self.menuInicial()
        else:
            res = d.obtener_buscados(nom)
            # Tabla bonita con RICH
            system("cls")
            table = Table(title="[bold green]Datos del Soldado[/bold green]", title_style="bold green", header_style="bold white", border_style="green")

            table.add_column("Campo", style="bold green")
            table.add_column("Valor", style="white")

            for x in res:
                table.add_row("ID", str(x['_id']))
                table.add_row("Nombre", x['identificacion']['nombre'])
                table.add_row("Arma", x['operacion']['equipo']['arma'])
                table.add_row("Vehículo", x['operacion']['equipo']['vehiculo'])
                table.add_row("Rango", x['registro']['detalle']['servicio']['rango'])
                table.add_row("Unidad", x['registro']['detalle']['servicio']['unidad'])
                estado = "Habilitado" if x['registro']['detalle']['servicio']['estado'] else "Deshabilitado"
                table.add_row("Estado", f"[green]{estado}[/green]" if estado == "Habilitado" else f"[red]{estado}[/red]")
                table.add_section()

            console.print(table)
            input(colored("Presione Enter...","green"))
            self.menuInicial()

#---------------------------------------------------------------------------------------------------------------------

    def buscar_id(self):
        system("cls")
        contenido = Align.center(Text.from_markup(f"[green]BUSCAR ID[/green]"), vertical="middle")
        panel = Panel(contenido, title="[green]roo@find[/green]", title_align="left",border_style="green", width=50, height=3)
        console.print(panel)
        id = int(input("Digite el ID Del Soldado a Buscar: "))
        can = d.cantidad_soldados_condicion(id)
        if can == 0:
            #----------------------------------------------------------------------------------------------------------------------
            # ALERTA
            system("cls")
            contenido = Align.center(Text.from_markup(f"[bold yellow]EL ID {id} NO ESTA REGISTRADO[/bold yellow]"), vertical="middle")
            panel = Panel(contenido, title="[red]ERROR: 404[/red]", title_align="left",border_style="yellow", width=50, height=3)
            console.print(panel)
            input(colored("Presione Enter...","yellow"))
            #----------------------------------------------------------------------------------------------------------------------
            self.menuInicial()
        else:
            system("cls")
            console.print(Panel.fit(f"[green]--- ¡El Soldado con ID: [bold]{id}[/bold] ha sido encontrado! ---[/green]\n", border_style="green"))
            input(colored("Presione Enter...","green"))
    
            res = d.obtener_por_id(id)

            # Tabla bonita con RICH
            system("cls")
            table = Table(title="[bold green]Datos del Soldado[/bold green]", title_style="bold green", header_style="bold white", border_style="green")

            table.add_column("Campo", style="bold green")
            table.add_column("Valor", style="white")

            for x in res:
                table.add_row("ID", str(x['_id']))
                table.add_row("Nombre", x['identificacion']['nombre'])
                table.add_row("Arma", x['operacion']['equipo']['arma'])
                table.add_row("Vehículo", x['operacion']['equipo']['vehiculo'])
                table.add_row("Rango", x['registro']['detalle']['servicio']['rango'])
                table.add_row("Unidad", x['registro']['detalle']['servicio']['unidad'])
                estado = "Habilitado" if x['registro']['detalle']['servicio']['estado'] else "Deshabilitado"
                table.add_row("Estado", f"[green]{estado}[/green]" if estado == "Habilitado" else f"[red]{estado}[/red]")
                table.add_section()

            console.print(table)
            system("pause")
            self.menuInicial()

#---------------------------------------------------------------------------------------------------------------------

    def actualizar_todos(self):
        system("cls")
        #----------------------------------------------------------------------------------------------------------------
        # Imprimir encabezado con RICH
        contenido = Align.center(Text.from_markup("[green]PROTOCOL: [ACTUALIZAR DATOS][/green]"), vertical="middle")
        panel = Panel(contenido,title="Overwrite @0x1F4", title_align="left",border_style="green", width=50, height=5)
        console.print(panel)
        #----------------------------------------------------------------------------------------------------------------
        id = int(input("Digite el ID del Soldado: "))
        can = d.cantidad_soldados_condicion(id)
        if can == 0:
            #----------------------------------------------------------------------------------------------------------------------
            # ALERTA
            system("cls")
            contenido = Align.center(Text.from_markup(f"[bold yellow]EL ID {id} NO ESTA REGISTRADO  [/bold yellow]"), vertical="middle")
            panel = Panel(contenido, title="[red]ERROR: 404[/red]", title_align="left",border_style="yellow", width=50, height=3)
            console.print(panel)
            input(colored("Presione Enter...","yellow"))
            #----------------------------------------------------------------------------------------------------------------------
            self.menuInicial()
        else:
            #Nombre
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="NOMBRE", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    nom=str(input("Ingrese el Nombre del Soldado: "))
                    if len(nom.strip())>2 and len(nom.strip())<=20:
                        break
                    elif (len(nom.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print("El Nombre debe tener entre 2 a 20 caracteres")
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Arma
            while True:
                try:
                    system("cls")
                    #-----------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="ARMA", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #----------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    arm=str(input("Ingrese el Arma Designada Al Soldado: "))
                    if len(arm.strip())>2 and len(arm.strip())<=20:
                        break
                    elif (len(arm.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("El Arma debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Vehiculo
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="VEHICULO", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    veh=str(input("Ingrese el Vehiculo Designado Al Soldado: "))
                    if len(veh.strip())>2 and len(veh.strip())<=20:
                        break
                    elif (len(veh.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("El Vehiculo debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Rango
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="RANGO", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    ran=str(input("Ingrese el Rango Del Soldado: "))
                    if len(ran.strip())>2 and len(ran.strip())<=20:
                        break
                    elif (len(ran.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("El RANGO debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Unidad
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="UNIDAD", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    uni=str(input("Ingrese La Unidad Designada Al Soldado: "))
                    if len(uni.strip())>2 and len(uni.strip())<=20:
                        break
                    elif (len(uni.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("La UNIDAD debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Estado
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="ESTADO", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    est=int(input("Ingrese La Estado Designada Al Soldado (1.Habilitado | 2.Deshabilitado): "))
                    if est == 1:
                        est = True
                        break
                    elif est == 2:
                        est = False
                        break
                    elif (est == 0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("Para Volver al Menu Presione 0 y luego ENTER","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause")

            datos_nuevos = {
            "_id": id,
            "identificacion": {
                "nombre": nom
            },
            "operacion": {
                "equipo": {
                "arma": arm,
                "vehiculo": veh
                }
            },
            "registro": {
                "detalle": {
                "servicio": {
                    "rango": ran,
                    "unidad": uni,
                    "estado": est
                        }
                    }
                }
            }
        
            nuevo = d.actualizar(id, datos_nuevos)
            system("cls")
            #--------------------------------------------------------------------------------------------------------------------------------------------------        
            contenido = Align.center(Text.from_markup(f"[bold green]Routeo inyectado con éxito. {id}[/bold green]"), vertical="middle")
            panel = Panel(contenido, title="CRC-32 validado.", title_align="left",border_style="green", width=50, height=5)
            console.print(panel)
            #--------------------------------------------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()

#---------------------------------------------------------------------------------------------------------------------

    def actualizar_nombre(self):
        system("cls")
        #----------------------------------------------------------------------------------------------------------------
        # Imprimir encabezado con RICH
        contenido = Align.center(Text.from_markup("[green]PROTOCOL: [ACTUALIZAR NOMBRE][/green]"), vertical="middle")
        panel = Panel(contenido,title="Overwrite @0x1F4", title_align="left",border_style="green", width=50, height=5)
        console.print(panel)
        #----------------------------------------------------------------------------------------------------------------
        id = int(input("Digite el ID del Soldado: "))
        can = d.cantidad_soldados_condicion(id)
        if can == 0:
            system("cls")
            #----------------------------------------------------------------------------------------------------------------
            # Imprimir encabezado con RICH
            contenido = Align.center(Text.from_markup(f"[red]EL ID:[{id}] NO EXISTE[/red]"), vertical="middle")
            panel = Panel(contenido,title="[bold yellow]error:404[/bold yellow]", title_align="left",border_style="red", width=50, height=5)
            console.print(panel)
            #----------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()
        else:
            #Nombre
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="NOMBRE", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    nom=str(input("Ingrese el Nombre del Soldado: "))
                    if len(nom.strip())>2 and len(nom.strip())<=20:
                        break
                    elif (len(nom.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print("El Nombre debe tener entre 2 a 20 caracteres")
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause")             
    

            datos_nuevos = {
            "_id": id,
            "identificacion": {
                "nombre": nom
                }
            }
        
            nuevo = d.actualizar(id, datos_nuevos)
            system("cls")
            #--------------------------------------------------------------------------------------------------------------------------------------------------        
            contenido = Align.center(Text.from_markup(f"[bold green]El Nombre Del Soldado {id} Actualizado![/bold green]"), vertical="middle")
            panel = Panel(contenido, title="CRC-32 validado.", title_align="left",border_style="green", width=50, height=5)
            console.print(panel)
            #--------------------------------------------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()

#---------------------------------------------------------------------------------------------------------------------

    def actualizar_equipo(self):
        system("cls")
        #----------------------------------------------------------------------------------------------------------------
        # Imprimir encabezado con RICH
        contenido = Align.center(Text.from_markup("[green]PROTOCOL: [ACTUALIZAR EQUIPO][/green]"), vertical="middle")
        panel = Panel(contenido,title="Overwrite @0x1F4", title_align="left",border_style="green", width=50, height=5)
        console.print(panel)
        #----------------------------------------------------------------------------------------------------------------
        id = int(input("Digite el ID del Soldado: "))
        can = d.cantidad_soldados_condicion(id)
        if can == 0:
            system("cls")
            #----------------------------------------------------------------------------------------------------------------
            # Imprimir encabezado con RICH
            contenido = Align.center(Text.from_markup(f"[red]EL ID:[{id}] NO EXISTE[/red]"), vertical="middle")
            panel = Panel(contenido,title="[bold yellow]error:404[/bold yellow]", title_align="left",border_style="red", width=50, height=5)
            console.print(panel)
            #----------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()
        else:
            #Arma
            while True:
                try:
                    system("cls")
                    #-----------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="ARMA", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #----------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    arm=str(input("Ingrese el Arma Designada Al Soldado: "))
                    if len(arm.strip())>2 and len(arm.strip())<=20:
                        break
                    elif (len(arm.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("El Arma debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Vehiculo
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="VEHICULO", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    veh=str(input("Ingrese el Vehiculo Designado Al Soldado: "))
                    if len(veh.strip())>2 and len(veh.strip())<=20:
                        break
                    elif (len(veh.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("El Vehiculo debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause")
           

            datos_nuevos = {
            "operacion": {
                "equipo": {
                "arma": arm,
                "vehiculo": veh
                    }
                }
            }
        
            nuevo = d.actualizar(id, datos_nuevos)
            system("cls")
            #--------------------------------------------------------------------------------------------------------------------------------------------------        
            contenido = Align.center(Text.from_markup(f"[bold green]El Equipo Del Soldado {id} Actualizado![/bold green]"), vertical="middle")
            panel = Panel(contenido, title="CRC-32 validado.", title_align="left",border_style="green", width=50, height=5)
            console.print(panel)
            #--------------------------------------------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()

#---------------------------------------------------------------------------------------------------------------------

    def actualizar_servicio(self):
        system("cls")
        #----------------------------------------------------------------------------------------------------------------
        # Imprimir encabezado con RICH
        contenido = Align.center(Text.from_markup("[green]PROTOCOL: [ACTUALIZAR SERVICIO][/green]"), vertical="middle")
        panel = Panel(contenido,title="Overwrite @0x1F4", title_align="left",border_style="green", width=50, height=5)
        console.print(panel)
        #----------------------------------------------------------------------------------------------------------------
        id = int(input("Digite el ID del Soldado: "))
        can = d.cantidad_soldados_condicion(id)
        if can == 0:
            system("cls")
            #----------------------------------------------------------------------------------------------------------------
            # Imprimir encabezado con RICH
            contenido = Align.center(Text.from_markup(f"[red]EL ID:[{id}] NO EXISTE[/red]"), vertical="middle")
            panel = Panel(contenido,title="[bold yellow]error:404[/bold yellow]", title_align="left",border_style="red", width=50, height=5)
            console.print(panel)
            #----------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()
        else:
            #Rango
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="RANGO", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    ran=str(input("Ingrese el Rango Del Soldado: "))
                    if len(ran.strip())>2 and len(ran.strip())<=20:
                        break
                    elif (len(ran.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("El RANGO debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Unidad
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="UNIDAD", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione ENTER (Sin Ingresar Datos)","grey"))
                    uni=str(input("Ingrese La Unidad Designada Al Soldado: "))
                    if len(uni.strip())>2 and len(uni.strip())<=20:
                        break
                    elif (len(uni.strip())==0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("La UNIDAD debe tener entre 2 a 20 caracteres","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause") 
            
            #Estado
            while True:
                try:
                    system("cls")
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    # Imprimir encabezado con RICH
                    contenido = Align.center(Text.from_markup("[green]PROTOCOL: [INYECCIÓN DE DATOS][/green]"), vertical="middle")
                    panel = Panel(contenido,title="ESTADO", title_align="left",border_style="green", width=50, height=5)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------------------------------------------------
                    print(colored("Para Volver al Menu Presione 0 y luego ENTER","grey"))
                    est=int(input("Ingrese La Estado Designada Al Soldado (1.Habilitado | 2.Deshabilitado): "))
                    if est == 1:
                        est = True
                        break
                    elif est == 2:
                        est = False
                        break
                    elif (est == 0):
                        self.menuInicial()
                    else:
                        #----------------------------------------------------------------------------------------------------------------------
                        # ERROR
                        system("cls")
                        contenido = Align.center(Text.from_markup("[bold yellow] ⚠︎ DATO INCORRECTO ⚠︎ [/bold yellow]"), vertical="middle")
                        panel = Panel(contenido, title="[red]ERROR[/red]", title_align="left",border_style="red", width=50, height=3)
                        console.print(panel)
                        print(colored("La Opcion Ingresada Es Invalida Intente Nuevamente","grey"))
                        print()
                        input(colored("Presione Enter...","yellow"))
                        #----------------------------------------------------------------------------------------------------------------------
                except Exception as e:
                    system("cls")
                    print(colored(f"Detalles del error: {e}","red"))
                    system("pause")

            datos_nuevos = {
            "registro": {
                "detalle": {
                "servicio": {
                    "rango": ran,
                    "unidad": uni,
                    "estado": est
                        }
                    }
                }
            }
        
            nuevo = d.actualizar(id, datos_nuevos)
            system("cls")
            #--------------------------------------------------------------------------------------------------------------------------------------------------        
            contenido = Align.center(Text.from_markup(f"[bold green]El Servicio Del Soldado {id} Actualizado![/bold green]"), vertical="middle")
            panel = Panel(contenido, title="CRC-32 validado.", title_align="left",border_style="green", width=50, height=5)
            console.print(panel)
            #--------------------------------------------------------------------------------------------------------------------------------------------------
            system("pause")
            self.menuInicial()

#---------------------------------------------------------------------------------------------------------------------

    def eliminar_soldado(self):
        try:
            system("cls")
        
            #--------------------------------------------------------------------------------------------------------------------------
            contenido = Align.center(Text.from_markup("[bold red]ELIMINAR REGISTRO [/bold red]"), vertical="middle")
            panel = Panel(contenido, title="[yellow]DROP@DATA: [/yellow]", title_align="left",border_style="red", width=50, height=3)
            console.print(panel)
            #--------------------------------------------------------------------------------------------------------------------------       

            print(colored("Para Volver al Menu Presione 0 y luego ENTER","grey"))
            id = int(input("Digite el ID Del Soldado a Eliminar: "))
            if id == 0:
                self.menuInicial()
            else:
                can = d.cantidad_soldados_condicion(id)
                if can == 0:
                    system("cls")
                    #--------------------------------------------------------------------------------------------------------------------------
                    contenido = Align.center(Text.from_markup(f"[red]EL USER@ROOT ID:[[/red]{id}[bold red]] NO EXISTE! [/bold red]"), vertical="middle")
                    panel = Panel(contenido, title="[yellow]DROP@DATA: [/yellow]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    #--------------------------------------------------------------------------------------------------------------------------  
                    input(colored("Presione Enter para continuar...", "red"))
                    self.menuInicial()
                else:
                    d.eliminar(id)
                    system("cls")
                    #--------------------------------------------------------------------------------------------------------------------------
                    contenido = Align.center(Text.from_markup(f"[bold red]EL SOLDADO CON ID {id} HA SIDO ELIMINADO [/bold red]"), vertical="middle")
                    panel = Panel(contenido, title="[yellow]DROP@DATA: [/yellow]", title_align="left",border_style="red", width=50, height=3)
                    console.print(panel)
                    #-------------------------------------------------------------------------------------------------------------------------- 
                    system("pause")
                    self.menuInicial()
        except Exception as e:
                system("cls")
                print(colored(f"Detalles del error: {e}", "red"))
                input(colored("Presione Enter para continuar...", "yellow"))

#---------------------------------------------------------------------------------------------------------------------
