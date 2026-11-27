
import json
import uuid
from datetime import datetime
from pathlib import Path


class Conversation:
    file = Path(__file__).parent / "data" / "conversations.json"

    def __init__(self, username):
        self.id = str(uuid.uuid4())
        self.username = username
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.messages = []

    def add_message(self, role, message):
        self.messages.append({
            "role": role,
            "message": message
        })

    def save(self):
        conversations = self.load_all()

        conversations = [
            c for c in conversations
            if c["id"] != self.id
        ]

        conversations.append({
            "id": self.id,
            "username": self.username,
            "date": self.date,
            "messages": self.messages
        })

        self.save_all(conversations)

    @classmethod
    def load_all(cls):
        if cls.file.exists():
            with open(cls.file, "r", encoding="utf-8") as f:
                return json.load(f)

        return []

    @classmethod
    def save_all(cls, conversations):
        cls.file.parent.mkdir(exist_ok=True)

        with open(cls.file, "w", encoding="utf-8") as f:
            json.dump(conversations, f, indent=4, ensure_ascii=False)

    @classmethod
    def get_history(cls, username):
        return [
            c for c in cls.load_all()
            if c["username"] == username
        ]

    @classmethod
    def delete(cls, username, conversation_id):
        conversations = cls.load_all()

        remaining = [
            c for c in conversations
            if not (
                c["username"] == username
                and c["id"] == conversation_id
            )
        ]

        cls.save_all(remaining)

    @classmethod
    def delete_user_history(cls, username):
        conversations = cls.load_all()

        remaining = [
            c for c in conversations
            if c["username"] != username
        ]

        cls.save_all(remaining)
