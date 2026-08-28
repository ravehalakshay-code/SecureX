# CipherVault - Secure Password Manager

A modern, secure password manager built with Python and Tkinter featuring end-to-end encryption, cryptographically secure password generation, and a clean GUI.

## Features

- **End-to-End Encryption**: All passwords encrypted with Fernet (AES-128) before storage
- **Secure Password Generation**: Cryptographically secure random passwords using Python's `secrets` module
- **Character Type Control**: Toggle uppercase, lowercase, numbers, and symbols
- **Guaranteed Character Types**: Generated passwords always contain at least one of each selected type
- **Password Strength Meter**: Real-time strength assessment
- **Auto-Clear Clipboard**: Copied passwords automatically cleared after 10 seconds
- **Search & Filter**: Instantly find entries in your vault
- **Modern UI**: Clean sidebar navigation with Dashboard, Vault, Generator views
- **Cross-Platform**: Runs on Windows, macOS, and Linux

## Screenshots

### Dashboard
Overview with statistics, recent entries, and quick actions
![Dashboard](Dashboard.png)

### Password Generator
Configure length, character types, generate, copy, and save passwords
![Generator](Generator.png)

### Vault
Search, add, edit, copy, and delete password entries
![Vault](Vault.png)

## Architecture

```
ciphervault/
├── main.py                 # Application entry point
├── config.py               # Configuration constants
├── requirements.txt        # Python dependencies
├── data/                   # Encrypted storage (auto-created)
│   ├── key.key            # Fernet encryption key
│   └── passwords.enc      # Encrypted password database
├── models/
│   └── password_entry.py  # PasswordEntry dataclass
├── services/
│   ├── password_generator.py  # Secure password generation
│   ├── encryption_manager.py  # Fernet encryption/decryption
│   ├── password_storage.py    # Encrypted CRUD operations
│   └── clipboard_manager.py   # Secure clipboard with auto-clear
└── ui/
    ├── app.py             # Main window with navigation
    ├── dashboard.py       # Overview & statistics
    ├── generator.py       # Password generator interface
    └── vault.py           # Password list & management
```

## Prerequisites

- **Python 3.8+** (tested on 3.10, 3.11, 3.12, 3.13)
- **pip** (Python package installer)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/useni5/CipherVault.git
cd CipherVault
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `cryptography>=41.0.0` - Fernet encryption
- `pyperclip>=1.8.2` - Cross-platform clipboard access

### 4. Run the Application

```bash
python main.py
```

## First Run

On first launch, CipherVault automatically:
1. Generates a unique encryption key (`data/key.key`)
2. Creates an encrypted password database (`data/passwords.enc`)
3. Opens the main window

**Important**: The `data/key.key` file is your master key. **Back it up securely** - without it, you cannot decrypt your passwords.

## Usage Guide

### Dashboard
- View total entries, unique sites, and recently added passwords
- Quick access buttons to add entries or generate passwords
- Recent entries list with one-click navigation

### Password Generator
1. **Adjust Length**: Use slider (4-64 characters)
2. **Select Character Types**: Toggle checkboxes for:
   - Uppercase (A-Z)
   - Lowercase (a-z)
   - Numbers (0-9)
   - Symbols (!@#$...)
3. **Generate**: Click "🎲 Generate Password"
4. **Copy**: Click "📋 Copy to Clipboard" (auto-clears in 10s)
5. **Save**: Click "💾 Save to Vault" to store with website/username

### Vault (Password Management)
- **Search**: Type in search box to filter entries instantly
- **Add Entry**: Click "➕ Add Entry" → fill form → Save
- **View/Edit**: Click any entry → action bar appears:
  - 📋 Copy Username
  - 📋 Copy Password
  - ✏️ Edit entry
  - 🗑️ Delete entry

### Settings
- Currently placeholder for future configuration options

## Security Notes

| Aspect | Implementation |
|--------|----------------|
| Encryption | Fernet (AES-128-GCM) via `cryptography` library |
| Key Storage | Local file (`data/key.key`) - **not** in repo |
| Password Generation | `secrets.SystemRandom()` - cryptographically secure |
| Clipboard | Auto-cleared after 10 seconds |
| Memory | Passwords only decrypted when needed |

### Best Practices
1. **Backup `data/key.key`** to a secure location (USB, password manager, printed)
2. **Use strong master password** for your OS/user account
3. **Don't share** the `data/` folder
4. **Regenerate key** if compromised: delete `data/key.key` and `data/passwords.enc`, restart app

## Configuration

Edit `config.py` to customize:

```python
DEFAULT_PASSWORD_LENGTH = 16      # Default generator length
CLIPBOARD_CLEAR_DELAY = 10000     # Auto-clear delay (ms)
```

Character sets can be modified in `config.py`:
```python
CHAR_SETS = {
    "uppercase": "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "lowercase": "abcdefghijklmnopqrstuvwxyz",
    "digits": "0123456789",
    "symbols": "!@#$%^&*()_+-=[]{}|;:,.<>?",
}
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'tkinter'"
- **Windows**: Reinstall Python with "tcl/tk and IDLE" checked
- **Ubuntu/Debian**: `sudo apt install python3-tk`
- **Fedora**: `sudo dnf install python3-tkinter`
- **macOS**: `brew install python-tk` (if using Homebrew Python)

### "Permission denied" on data folder
```bash
chmod 700 data/
chmod 600 data/key.key data/passwords.enc
```

### Forgot encryption key / lost key.key
**Cannot recover**. You must delete `data/key.key` and `data/passwords.enc` and start fresh.

### Application won't start
1. Ensure virtual environment is activated
2. Run `pip install -r requirements.txt` again
3. Check Python version: `python --version` (needs 3.8+)

## Development

### Run from Source
```bash
git clone https://github.com/useni5/CipherVault.git
cd CipherVault
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
python main.py
```

### Project Structure for Contributors
- **Services**: Business logic, no UI dependencies
- **Models**: Pure data classes
- **UI**: Tkinter views, receive `app` reference for service access
- **Config**: All constants, no logic

### Adding Features
1. Add service logic in `services/`
2. Create UI in `ui/` following existing patterns
3. Register view in `ui/app.py`
4. Add navigation button in `_create_sidebar()`

## License

MIT License - see [LICENSE](LICENSE) for details.

## Support

- **Issues**: https://github.com/useni5/CipherVault/issues
- **Discussions**: https://github.com/useni5/CipherVault/discussions

---

**Remember**: Your encryption key (`data/key.key`) is the only way to decrypt your passwords. **Back it up!**