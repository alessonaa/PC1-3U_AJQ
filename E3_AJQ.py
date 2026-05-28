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

# Tupla que contiene los salarios de los empleados
salarios = (6500, 2710, 1800, 140, 1300, 4660, 3800, 300, 60, 60)
#Inicializamos la suma total
total = 0
# Recorremos la tupla y sumamos los salarios
for salario in salarios:
    total += salario
# Mostramos el total acumulado
print(Fore.YELLOW + f" 🎉. Total acumulado: Q{total} 🎉")
