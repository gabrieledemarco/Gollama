from ai_dev_agent.agent.core.base_agent import AIDevAgent
import os

RESET = "\033[0m"
GREEN = "\033[92m"
CYAN = "\033[96m"
GRAY = "\033[90m"
BOLD = "\033[1m"

import threading
import time
import sys

thinking = False

def thinking_spinner():
    symbols = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
    i = 0
    while thinking:
        sys.stdout.write(f"\r🤖 {symbols[i]}")
        sys.stdout.flush()
        i = (i + 1) % len(symbols)
        time.sleep(0.1)
    print("\r", end="")


def print_banner():
    os.system('cls' if os.name == 'nt' else 'clear')

    print(GREEN + r"""
   ██████╗   ███╗   ██╗ ██╗      ██╗ █████╗ ███╗   ███╗ █████╗ 
   ██╔══██╗ ████║  ██╔╝ ██║      ██║██╔══██╗████╗ ████║██╔══██╗
   ██████╔╝ ██╔██║ ██╔╝  ██║      ██║███████║██╔████╔██║███████║
   ██╔══██╗ ██║╚██╗██║   ██║      ██║██╔══██║██║╚██╔╝██║██╔══██║
   ██║  ██║ ██║ ╚████║   ███████╗ ██║██║  ██║██║ ╚═╝ ██║██║  ██║
   ╚═╝  ╚═╝ ╚═╝  ╚═══╝   ╚══════╝ ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝
""" + RESET)

    print(CYAN + BOLD + "                     G O L L A M A   D E V   A G E N T" + RESET)
    print(GRAY + "            AI‑powered Development Assistant — Ollama + Python\n" + RESET)

    print(GRAY + " Comandi disponibili:" + RESET)
    print("   • exit        → chiudi l'agente")
    print("   • unsafe on   → abilita accesso completo al PC  ⚠️")
    print("   • unsafe off  → ritorna alla sandbox sicura\n")
    print(GREEN + " Sistema pronto. Buon lavoro, sviluppatore.\n" + RESET)


def main():
    print_banner()

    unsafe = False
    agent = AIDevAgent(unsafe=unsafe)

    while True:
        user_input = input("Tu > ")

        if user_input.lower() in ("exit", "quit"):
            print("Chiusura agente...")
            break

        if user_input.lower() == "unsafe on":
            unsafe = True
            agent = AIDevAgent(unsafe=True)
            print("Modalità UNSAFE attivata: l'agente può agire sul filesystem e lanciare comandi.")
            continue

        if user_input.lower() == "unsafe off":
            unsafe = False
            agent = AIDevAgent(unsafe=False)
            print("Modalità UNSAFE disattivata: ritorno alla sandbox.")
            continue

        #Avvia spinner
        thinking = True
        spinner_thread = threading.Thread(target=thinking_spinner)
        spinner_thread.start()

        # Chiamata all'agente
        response = agent.process(user_input)

        # Ferma spinner
        thinking = False
        spinner_thread.join()

        print(f"Agente > {response}\n")


if __name__ == "__main__":
    main()
