import secrets
import string
from typing import List

from config import CHAR_SETS, DEFAULT_PASSWORD_LENGTH


class PasswordGenerator:
    def __init__(self):
        self.length = DEFAULT_PASSWORD_LENGTH
        self.use_uppercase = True
        self.use_lowercase = True
        self.use_digits = True
        self.use_symbols = True

    def set_length(self, length: int) -> None:
        self.length = max(4, min(length, 128))

    def set_char_type(self, char_type: str, enabled: bool) -> None:
        if char_type == "uppercase":
            self.use_uppercase = enabled
        elif char_type == "lowercase":
            self.use_lowercase = enabled
        elif char_type == "digits":
            self.use_digits = enabled
        elif char_type == "symbols":
            self.use_symbols = enabled

    def _build_charset(self) -> str:
        charset = ""
        if self.use_uppercase:
            charset += CHAR_SETS["uppercase"]
        if self.use_lowercase:
            charset += CHAR_SETS["lowercase"]
        if self.use_digits:
            charset += CHAR_SETS["digits"]
        if self.use_symbols:
            charset += CHAR_SETS["symbols"]
        return charset

    def _get_required_chars(self) -> List[str]:
        required = []
        if self.use_uppercase:
            required.append(secrets.choice(CHAR_SETS["uppercase"]))
        if self.use_lowercase:
            required.append(secrets.choice(CHAR_SETS["lowercase"]))
        if self.use_digits:
            required.append(secrets.choice(CHAR_SETS["digits"]))
        if self.use_symbols:
            required.append(secrets.choice(CHAR_SETS["symbols"]))
        return required

    def generate(self) -> str:
        charset = self._build_charset()
        if not charset:
            raise ValueError("At least one character type must be enabled")

        required_chars = self._get_required_chars()
        remaining_length = self.length - len(required_chars)

        if remaining_length < 0:
            self.length = len(required_chars)
            remaining_length = 0

        password_chars = required_chars + [
            secrets.choice(charset) for _ in range(remaining_length)
        ]
        secrets.SystemRandom().shuffle(password_chars)
        return "".join(password_chars)