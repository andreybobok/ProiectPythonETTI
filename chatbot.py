
import json
import random
import unicodedata
from pathlib import Path


class Chatbot:
    def __init__(self):
        self.file = Path(__file__).parent / "data" / "rules.json"
        self.load_rules()

    def load_rules(self):
        with open(self.file, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.rules = data["rules"]
        self.default_answer = data["default_answer"]

    def save_rules(self):
        data = {
            "rules": self.rules,
            "default_answer": self.default_answer
        }

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def normalize(self, text):
        text = text.lower().strip()
        text = unicodedata.normalize("NFD", text)

        return "".join(
            c for c in text
            if not unicodedata.combining(c)
        )

    def get_response(self, message):
        message = self.normalize(message)

        for rule in self.rules:
            if message == self.normalize(rule["question"]):
                return random.choice(rule["answers"])

        return self.default_answer

    def add_rule(self, question, answer):
        question = self.normalize(question)

        if not question or not answer.strip():
            return False

        for rule in self.rules:
            if self.normalize(rule["question"]) == question:
                return False

        self.rules.append({
            "question": question,
            "answers": [answer]
        })

        self.save_rules()
        return True

    def edit_rule(self, question, new_answer):
        if not new_answer.strip():
            return False

        for rule in self.rules:
            if self.normalize(rule["question"]) == self.normalize(question):
                rule["answers"] = [new_answer]
                self.save_rules()
                return True

        return False

    def delete_rule(self, question):
        for rule in self.rules:
            if self.normalize(rule["question"]) == self.normalize(question):
                self.rules.remove(rule)
                self.save_rules()
                return True

        return False
