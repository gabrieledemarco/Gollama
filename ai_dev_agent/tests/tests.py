from ai_dev_agent.agent.core.base_agent import AIDevAgent


def main():
    print("=== AI Dev Agent (CLI) ===")
    print("Scrivi 'exit' per uscire.\n")

    agent = AIDevAgent()

    while True:
        user_input = input("Tu > ")

        if user_input.lower() in ("exit", "quit"):
            print("Chiusura agente...")
            break

        response = agent.process(user_input)
        print(f"Agente > {response}\n")


if __name__ == "__main__":
    main()
