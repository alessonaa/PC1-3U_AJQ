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

# Creamos una tupla de tuplas, cada una con nombre y precio de productos
productos = (("Laptop HP", 6500), ("Impresora HP", 2710), ("Monitor", 1800), ("Mouse", 140),
             ("Impresora HP Smart", 1300), ("Laptop ASUS", 4660), ("Laptop Lenovo", 3800),
             ("Audifonos HYPER X", 300), ("Audifonos MANHATTAN", 60), ("Audifonos MANHATTAN", 60))
#Mostramos titulo del listado
print(Fore.LIGHTCYAN_EX + "🖥️. ¡ LISTADO DE PRODUCTOS TECNOLÓGICOS DISPONIBLES ! : ")
print (" ")
# Recorremos la tupla y mostramos los productos
for producto, precio in productos:
    print(Fore.CYAN +f"🗝️ {producto} : Q{precio}")

