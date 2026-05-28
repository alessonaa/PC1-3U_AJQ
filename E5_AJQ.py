# -----------------------------------------
#           A L E S S A N D R A
# -----------------------------------------

import pyfiglet
from colorama import init, Fore, Back, Style
init()
from rich.console import Console
console = Console()
titulo = pyfiglet.figlet_format("- A l e s s i t a - ")
print(Fore.LIGHTMAGENTA_EX + titulo + Style.RESET_ALL)

# Tupla que contiene las opciones del menú como pares (código, descripción)
menu_soporte = (
    ("1", "Ver tickets abiertos"),
    ("2", "Registrar nuevo ticket"),
    ("3", "Cerrar ticket"),
    ("4", "Salir del sistema")
)
# Titulo del sistema
print(Fore.RESET + "🔏 Menú de Soporte Técnico 🔏")
# Mostramos cada opción usando un ciclo
for codigo, descripcion in menu_soporte:
    print(Fore.MAGENTA + f"🫡 {codigo}. {descripcion}")
#Iniciamos un bucle para que el usuario interactue
while True:
    # Solicitamos una opción
    opcion = input(Fore.RESET + "Seleccione una opción (1-4) : ")

    # Evaluamos cada opción usando condicionales
    if opcion == "1":
        print(Fore.MAGENTA + " 📋 Mostrando tickets abiertos ... ")
    elif opcion == "2":
        print(Fore.LIGHTBLUE_EX +" 🧐 Iniciando registro de nuevo ticket ... ")
    elif opcion == "3":
        print(Fore.CYAN + "Ticket cerrado correctamente. 🪄")
    elif opcion == "4":
        print( Fore.YELLOW + " 🫡 Saliendo del sistema. ¡ Gracias ! 🫡")
        break # Salimos del bucle
    else:
        print(Fore.RED + " ✖️ Opción inválida. Intente nuevamente. ✖️")





