import json
import os
from typing import List, Optional

from config import PASSWORDS_FILE
from models.password_entry import PasswordEntry
from services.encryption_manager import EncryptionManager


class PasswordStorage:
    def __init__(self, encryption_manager: EncryptionManager):
        self.encryption = encryption_manager
        self._entries: List[PasswordEntry] = []
        self._load()

    def _load(self) -> None:
        if not os.path.exists(PASSWORDS_FILE):
            self._entries = []
            return
        try:
            with open(PASSWORDS_FILE, "rb") as f:
                decrypted = self.encryption.decrypt(f.read())
            data = json.loads(decrypted)
            self._entries = [PasswordEntry.from_dict(item) for item in data]
        except Exception:
            self._entries = []

    def _save(self) -> None:
        data = [entry.to_dict() for entry in self._entries]
        encrypted = self.encryption.encrypt(json.dumps(data))
        os.makedirs(os.path.dirname(PASSWORDS_FILE), exist_ok=True)
        with open(PASSWORDS_FILE, "wb") as f:
            f.write(encrypted)

    def get_all(self) -> List[PasswordEntry]:
        return self._entries.copy()

    def search(self, query: str) -> List[PasswordEntry]:
        if not query:
            return self.get_all()
        return [e for e in self._entries if e.matches_search(query)]

    def add(self, entry: PasswordEntry) -> None:
        self._entries.append(entry)
        self._save()

    def update(self, index: int, entry: PasswordEntry) -> bool:
        if 0 <= index < len(self._entries):
            self._entries[index] = entry
            self._save()
            return True
        return False

    def delete(self, index: int) -> bool:
        if 0 <= index < len(self._entries):
            self._entries.pop(index)
            self._save()
            return True
        return False

    def get_by_index(self, index: int) -> Optional[PasswordEntry]:
        if 0 <= index < len(self._entries):
            return self._entries[index]
        return None