
import json
import hashlib
import secrets
from pathlib import Path


class User:
    def __init__(self, username, password_hash, salt):
        self.username = username
        self.password_hash = password_hash
        self.salt = salt

    def get_role(self):
        return "user"


class Admin(User):
    def get_role(self):
        return "admin"


class UserManager:
    def __init__(self):
        self.file = Path(__file__).parent / "data" / "users.json"
        self.users = []
        self.load_users()

    def hash_password(self, password, salt):
        return hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            600000
        ).hex()

    def load_users(self):
        if self.file.exists():
            with open(self.file, "r", encoding="utf-8") as f:
                for data in json.load(f):
                    if data["role"] == "admin":
                        user = Admin(
                            data["username"],
                            data["password_hash"],
                            data["salt"]
                        )
                    else:
                        user = User(
                            data["username"],
                            data["password_hash"],
                            data["salt"]
                        )

                    self.users.append(user)

    def save_users(self):
        data = []

        for user in self.users:
            data.append({
                "username": user.username,
                "password_hash": user.password_hash,
                "salt": user.salt,
                "role": user.get_role()
            })

        self.file.parent.mkdir(exist_ok=True)

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def register(self, username, password):
        username = username.strip().lower()

        if not username or len(password) < 8:
            return False

        for user in self.users:
            if user.username == username:
                return False

        salt = secrets.token_hex(16)
        password_hash = self.hash_password(password, salt)

        self.users.append(User(username, password_hash, salt))
        self.save_users()

        return True

    def login(self, username, password):
        username = username.strip().lower()

        for user in self.users:
            if user.username == username:
                if user.password_hash == self.hash_password(
                    password, user.salt
                ):
                    return user

        return None

    def delete_user(self, username):
        username = username.strip().lower()

        for user in self.users:
            if user.username == username:
                if user.get_role() == "admin":
                    return False

                self.users.remove(user)
                self.save_users()
                return True

        return False
