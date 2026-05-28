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

# Definimos tuplas con los nombres de los empleados presentes por dia
lunes = ("Mateito", "Gabrielito", "Cristina")
martes = ("Mateito", "Sofia", "Hellen")
miercoles = ("Gabrielito", "Cristina", "Hellen")
jueves = ("Gabriela", "Leslie", "Karen")
viernes = ("Mateito", "Cristina", "Hellen")
# Solicitamos al usuario el nombre del empleado a revisar
nombre = input(Fore.LIGHTCYAN_EX + " 🪄. Ingrese el nombre del empleado para su asistencia: ")
# Inicializamos el contador de dias presente
presente = 0
# Verificamos si el empleado estuvo presente cada dia
if nombre in lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1
# Mostramos cuantos dias asistio el empleado
print(Fore.YELLOW + f" 📋. {nombre} asistio {presente} dias.")