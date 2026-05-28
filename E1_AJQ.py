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

# Creamos una tupla con los nombre de empleados autorizados
empleados_autorizados = ("Mateito", "Gabriel", "Alessandra", "Nohemy", "Sofia", "Bianca", "Sara", "Lucia", "Leslie", "Karen")
# Mensaje de bienvenida al sistema
print(Fore.CYAN + " 🔓. ¡ Verificación de acceso al sistema ! .🔓")
print(Fore.LIGHTCYAN_EX + " 💌 B I E N V E N I D O / A 💌 ")
# Solicitamos el nombre del usuario
nombre = input(Fore.YELLOW + " 🪄. Ingrese su nombre: ")
# Verificamos si el nombre está dentro de la tupla
if nombre in empleados_autorizados:
    print(Fore.GREEN + f" 🎉. Acceso concedido a {nombre} 🎉")
else:
    print(Fore.RED + " 🚫. Acceso denegado 🚫")
