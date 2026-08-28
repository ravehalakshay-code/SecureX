import os
from cryptography.fernet import Fernet

from config import KEY_FILE


class EncryptionManager:
    def __init__(self):
        self._fernet: Fernet | None = None
        self._load_or_generate_key()

    def _load_or_generate_key(self) -> None:
        if os.path.exists(KEY_FILE):
            with open(KEY_FILE, "rb") as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            os.makedirs(os.path.dirname(KEY_FILE), exist_ok=True)
            with open(KEY_FILE, "wb") as f:
                f.write(key)
        self._fernet = Fernet(key)

    @property
    def fernet(self) -> Fernet:
        if self._fernet is None:
            self._load_or_generate_key()
        return self._fernet

    def encrypt(self, data: str) -> bytes:
        return self.fernet.encrypt(data.encode())

    def decrypt(self, encrypted_data: bytes) -> str:
        return self.fernet.decrypt(encrypted_data).decode()

    def encrypt_bytes(self, data: bytes) -> bytes:
        return self.fernet.encrypt(data)

    def decrypt_bytes(self, encrypted_data: bytes) -> bytes:
        return self.fernet.decrypt(encrypted_data)