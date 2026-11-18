
from chatbot import (
    load_rules,
    get_response,
    save_history,
    load_history
)


def main():
    rules = load_rules()
    history = load_history()

    print("Chatbot pornit!")
    print("Comenzi disponibile:")
    print("  exit - inchide aplicatia")
    print("  history - afiseaza istoricul")
    print("  clear - sterge istoricul")
    print()

    while True:
        message = input("Tu: ").strip()

        if message.lower() == "exit":
            print("Chatbot: La revedere!")
            break

        elif message.lower() == "history":
            if not history:
                print("Nu exista mesaje in istoric.")
            else:
                for entry in history:
                    print(f"{entry['role']}: {entry['message']}")
            continue

        elif message.lower() == "clear":
            history = []
            save_history(history)
            print("Istoricul a fost sters.")
            continue

        elif not message:
            continue

        response = get_response(message, rules)
        print("Chatbot:", response)

        history.append({
            "role": "Tu",
            "message": message
        })

        history.append({
            "role": "Chatbot",
            "message": response
        })

        save_history(history)


if __name__ == "__main__":
    main()
