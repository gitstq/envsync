"""
EnvSync - A lightweight, secure CLI tool for syncing and managing environment variables.

Features:
- 🔐 AES-256-GCM encryption for secure storage
- 🔄 Smart sync with conflict detection
- 👥 Team sharing via public key encryption
- 📦 Zero external dependencies at runtime
- 🌍 Cross-platform support (Windows, macOS, Linux)
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__license__ = "MIT"

from .core import EnvSync
from .storage import EnvStorage, EnvEntry
from .crypto import CryptoManager

__all__ = [
    "EnvSync",
    "EnvStorage",
    "EnvEntry",
    "CryptoManager",
    "__version__",
]
