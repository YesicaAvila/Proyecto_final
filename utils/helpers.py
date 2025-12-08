import os
from colorama import init, Fore, Style

init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_titulo(texto):
    """Color Magenta con estilo brillante """
    formato = Fore.MAGENTA + Style.BRIGHT
    print("\n" + formato + "===================================")
    print(formato + f"{texto.upper()}")
    print(formato + "===================================")
    print(Style.RESET_ALL)

def imprimir_error(texto):
    """Imprime un mensaje de error en color rojo."""
    print(f"{Fore.RED}🚩 Error: {texto}")

def imprimir_exito(texto):
    """Imprime un mensaje de éxito en color verde."""
    print(f"{Fore.GREEN}✔ {texto}")

def imprimir_aviso(mensaje):
    """Imprime un mensaje de aviso o cancelación en color amarillo."""
    print(f"{Fore.YELLOW} ⚠️ AVISO:{Style.RESET_ALL} {mensaje}")

def validar_input_string(prompt):
    """
    Valida inputs de tipo string.
    Arg:
        prompt: Mensaje para el usuario de que inserte un valor. El campo no puede estar vacio
    """
    while True:
        entrada = input(prompt).strip()

        if not entrada:
            print("❌ Este campo no puede estar vacío. Vuelve a intentar")
        else:
            return entrada

def validar_input_num(prompt, tipo=int, valor_minimo=None):
    """
    Valida input de tipo numerico.
    Arg: 
        promp: Mensaje para el usuario
        tipo: Valor numero o float
        valor_minimo: Valor aceptable ingresado por el usuario. Por defecto None
    """
    while True:
        try:
            entrada = input(prompt).strip()
            numero = tipo(entrada)

            if valor_minimo is not None and numero < valor_minimo:
                print(f"❌ Error: El número debe ser mayor o igual a {valor_minimo}.")
                continue

            return numero
        
        except ValueError:
            print("❌ Error: Por favor, ingrese un número entero valido.")