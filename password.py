import sys
import os
import time
from datetime import datetime

os.system('')
now = datetime.now()
start_time = now.strftime("%Y-%m-%d %H:%M:%S")

# Color codes (ANSI escape sequences)
LIGHT_BLUE = "\033[38;2;147;161;255m"  # Foreground text color
DARK_BLUE = "\033[38;2;60;64;105m"     # Drop shadow color
RESET = "\033[0m"
GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"

def print_banner():
    # Multi-line representation of "PASSGENERATOR 1.0"
    banner = [
        ("█▀█ █▀█ █▀ █▀ █▀▀ █▀▀ █▄░█ █▀▀ █▀█ █▀█ ▀█▀ █▀█ █▀█ ", "  █▀█ █▄█"),
        ("█▀▀ █▀█ ▄█ ▄█ █▄█ ██▄ █░▀█ ██▄ █▀▄ █▀█ ░█░ █▄█ █▀▄ ", " ▀ █▄▄ █▄█")
    ]

    # Block art for PASSGENERATOR
    art = [
        " █▀█ █▀█ █▀ █▀ █▀▀ █▀▀ █▄░█ █▀▀ █▀█ █▀█ ▀█▀ █▀█ █▀█ ",
        " █▀▀ █▀█ ▄█ ▄█ █▄█ ██▄ █░▀█ ██▄ █▀▄ █▀█ ░█░ █▄█ █▀▄ "
    ]
    
    # Custom rendered output using Unicode block characters
    # Outer block structure representing the image style:
    line1 = "█▀█ ███ █▀█ █▀█ █▀▀ ███ █▄░█ █▀▀ █▀█ ███ ▀█▀ ███ █▀█"
    line2 = "█▀▀ █▀█ ▄█▀ ▄█▀ █▄█ █▄█ █░▀█ █▄█ █▀▄ █▀█ ░█░ █▄█ █▀▄  1.0"

    print(f"\n{LIGHT_BLUE}{line1}{RESET}")
    print(f"{DARK_BLUE}{line2}{RESET}\n")

# Simple, reliable pyfiglet fallback alternative
def print_pyfiglet_version():
    try:
        import pyfiglet
        banner = pyfiglet.figlet_format("PASSGENERATOR", font="ansishadow")
        print(f"{LIGHT_BLUE}{banner}{RESET}")
    except ImportError:
        pass

if __name__ == "__main__":
    print_banner()


print(DARK_BLUE + "=" * 100 + RESET)

print(f"  {CYAN}Creator{RESET}      : Ravaha Rizwan")
print(f"  {CYAN}Version{RESET}      : {GREEN}1.1.0{RESET} (Advanced)")
print(f"  {CYAN}Tool Opened {RESET} : {start_time}\n")

print(LIGHT_BLUE + "=" * 100 + RESET)
print(f"  {CYAN}Description{RESET}  : A lightweight The 4-to-8 Digit PIN Generator instantly creates custom numeric password")
print(f"  lists for security auditing. It exports duplicate-free randomized or sequential combinations directly to \n  .txt files.")
print(LIGHT_BLUE + "=" * 100 + RESET)
print("\n")

print(RED + "=" * 100 )
print("START CREATING".center(100))
print("=" * 100 + RESET)

def error (question) :
    while True :
        try:
            q = input(f"\n {question}").strip()
            if not q :
                print(f"{RED}[!] Error : Input a value here.{RESET}")
                continue
            usrinpt = int(q)
            return usrinpt
        except ValueError :
            print(f"{RED}Enter Number only not letters{RESET}")

A = "[1] Enter Password digit you need      : "
a = error(A)
B = "[2] Enter Password list Final Number   : "
b = error(B)
while True:
    C = input(" \n [3] Enter password file saved as name  : ").strip()
    if not C :
        print(f"{RED}[!] Error : Input a value here.{RESET}")
        continue
    break

def outpt(output_file, end , digit):
    with open(output_file, "w") as f:
        # range includes 'start' up to 'end' (inclusive)
        for num in range(1, end + 1):
            # :04d formats numbers with leading zeros up to 4 digits (e.g., 0001, 0002)
            f.write(f"{num:0{digit}d}\n")
    print(f"\n\n{GREEN}Password genarated and save as {output_file}.{RESET} ")

fin = str(C)
outpt(f"{C}.txt", b ,a)


