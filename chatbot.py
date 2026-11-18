
import json
import random
import unicodedata


def load_rules():
    # Citim regulile din fisierul JSON
    with open("rules.json", "r", encoding="utf-8") as file:
        return json.load(file)


def normalize_text(text):
    # Transformam textul in litere mici
    text = text.lower().strip()

    # Eliminam diacriticele
    text = unicodedata.normalize("NFD", text)
    text = "".join(
        char for char in text
        if unicodedata.category(char) != "Mn"
    )

    return text


def get_response(message, data):
    # Normalizam mesajul utilizatorului
    message = normalize_text(message)

    # Cautam intrebarea in lista de reguli
    for rule in data["rules"]:
        question = normalize_text(rule["question"])

        if message == question:
            return random.choice(rule["answers"])

    # Raspuns pentru intrebarile necunoscute
    return data["default_answer"]


def save_history(history):
    # Salvam conversatia intr-un fisier JSON
    with open("history.json", "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


def load_history():
    # Incarcam conversatia salvata anterior
    try:
        with open("history.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
