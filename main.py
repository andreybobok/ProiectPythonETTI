
from users import UserManager
from chatbot import Chatbot
from conversations import Conversation
from getpass import getpass


def create_user(manager):
    username = input("Username: ")
    password = getpass("Parola: ")

    if manager.register(username, password):
        print("Cont creat cu succes.")
    else:
        print("Username invalid, existent sau parola prea scurta.")


def delete_user(manager):
    username = input("Username de sters: ").strip().lower()

    confirm = input("Stergi contul si istoricul acestuia? (da/nu): ")

    if confirm.strip().lower() != "da":
        print("Operatiune anulata.")
        return

    if manager.delete_user(username):
        Conversation.delete_user_history(username)
        print("Utilizator si istoric sterse.")
    else:
        print("Utilizatorul nu exista sau este administrator.")


def start_conversation(user, bot):
    conversation = Conversation(user.username)

    print("\n--- CONVERSATIE NOUA ---")
    print("/save - Salveaza conversatia")
    print("/exit - Salveaza si iesi")
    print("Mesajele sunt salvate si automat.")

    while True:
        message = input("Tu: ").strip()

        if message.lower() in ["/exit", "exit"]:
            if conversation.messages:
                conversation.save()
                print("Conversatie salvata.")

            print("Conversatie incheiata.")
            break

        elif message.lower() == "/save":
            if conversation.messages:
                conversation.save()
                print("Conversatie salvata.")
            else:
                print("Conversatia este goala.")

            continue

        if not message:
            continue

        response = bot.get_response(message)

        print("Chatbot:", response)

        conversation.add_message("user", message)
        conversation.add_message("bot", response)
        conversation.save()


def show_history(user):
    history = Conversation.get_history(user.username)

    if not history:
        print("Nu exista conversatii salvate.")
        return

    for i, conversation in enumerate(history, 1):
        print(f"\nConversatia {i} - {conversation['date']}")

        for message in conversation["messages"]:
            print(message["role"], ":", message["message"])


def delete_conversation(user):
    history = Conversation.get_history(user.username)

    if not history:
        print("Nu exista conversatii.")
        return

    for i, conversation in enumerate(history, 1):
        print(f"{i}. {conversation['date']}")

    choice = input("Numarul conversatiei: ")

    if choice.isdigit() and 1 <= int(choice) <= len(history):
        conversation = history[int(choice) - 1]

        Conversation.delete(user.username, conversation["id"])
        print("Conversatie stearsa.")
    else:
        print("Optiune invalida.")


def admin_menu(user, bot, manager):
    if user.get_role() != "admin":
        return

    while True:
        print("\n--- ADMINISTRARE ---")
        print("1. Vizualizare reguli")
        print("2. Adaugare regula")
        print("3. Modificare regula")
        print("4. Stergere regula")
        print("5. Vizualizare utilizatori")
        print("6. Creare utilizator")
        print("7. Stergere utilizator")
        print("0. Inapoi")

        choice = input("Alege: ")

        if choice == "1":
            for rule in bot.rules:
                print(rule["question"], ":", rule["answers"])

        elif choice == "2":
            question = input("Intrebare: ")
            answer = input("Raspuns: ")

            if bot.add_rule(question, answer):
                print("Regula adaugata.")
            else:
                print("Regula nu a putut fi adaugata.")

        elif choice == "3":
            question = input("Intrebarea existenta: ")
            answer = input("Raspuns nou: ")

            if bot.edit_rule(question, answer):
                print("Regula modificata.")
            else:
                print("Modificare esuata.")

        elif choice == "4":
            question = input("Intrebarea de sters: ")

            if bot.delete_rule(question):
                print("Regula stearsa.")
            else:
                print("Regula nu exista.")

        elif choice == "5":
            for account in manager.users:
                print(account.username, "-", account.get_role())

        elif choice == "6":
            create_user(manager)

        elif choice == "7":
            delete_user(manager)

        elif choice == "0":
            break

        else:
            print("Optiune invalida.")


def user_menu(user, bot, manager):
    while True:
        print(f"\n--- Bine ai venit, {user.username} ---")
        print("1. Conversatie noua")
        print("2. Vizualizare istoric")
        print("3. Stergere conversatie")

        if user.get_role() == "admin":
            print("4. Administrare")

        print("0. Deconectare")

        choice = input("Alege: ")

        if choice == "1":
            start_conversation(user, bot)

        elif choice == "2":
            show_history(user)

        elif choice == "3":
            delete_conversation(user)

        elif choice == "4" and user.get_role() == "admin":
            admin_menu(user, bot, manager)

        elif choice == "0":
            break

        else:
            print("Optiune invalida.")


def main():
    manager = UserManager()
    bot = Chatbot()

    while True:
        print("\n--- CHATBOT ---")
        print("1. Creare cont")
        print("2. Autentificare")
        print("0. Iesire")

        choice = input("Alege: ")

        if choice == "1":
            create_user(manager)

        elif choice == "2":
            username = input("Username: ")
            password = getpass("Parola: ")

            user = manager.login(username, password)

            if user:
                user_menu(user, bot, manager)
            else:
                print("Date de autentificare incorecte.")

        elif choice == "0":
            print("La revedere!")
            break

        else:
            print("Optiune invalida.")


if __name__ == "__main__":
    main()
