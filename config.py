import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
KEY_FILE = os.path.join(DATA_DIR, "key.key")
PASSWORDS_FILE = os.path.join(DATA_DIR, "passwords.enc")

DEFAULT_PASSWORD_LENGTH = 16
CLIPBOARD_CLEAR_DELAY = 10000

CHAR_SETS = {
    "uppercase": "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "lowercase": "abcdefghijklmnopqrstuvwxyz",
    "digits": "0123456789",
    "symbols": "!@#$%^&*()_+-=[]{}|;:,.<>?",
}