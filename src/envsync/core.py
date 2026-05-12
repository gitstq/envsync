"""
Core module for EnvSync - Main application logic.
"""

import json
from pathlib import Path
from typing import Optional, List, Dict, Any
from datetime import datetime
import os
import secrets

from .storage import EnvStorage, EnvEntry
from .crypto import CryptoManager


class EnvSync:
    """Main EnvSync application class."""
    
    def __init__(self, config_dir: Optional[Path] = None):
        """Initialize EnvSync.
        
        Args:
            config_dir: Optional custom config directory
        """
        self.config_dir = config_dir or self._get_default_config_dir()
        self.config_path = self.config_dir / "config.json"
        self.storage_path = self.config_dir / "default.envsync"
        self.keys_dir = self.config_dir / "keys"
        self._storage: Optional[EnvStorage] = None
        self._crypto: Optional[CryptoManager] = None
    
    @staticmethod
    def _get_default_config_dir() -> Path:
        """Get the default configuration directory."""
        # Cross-platform config directory
        if os.name == "nt":  # Windows
            base = Path(os.environ.get("APPDATA", "~"))
        elif os.name == "darwin":  # macOS
            base = Path.home() / "Library" / "Application Support"
        else:  # Linux and others
            base = Path.home() / ".config"
        
        return base / "envsync"
    
    @property
    def storage(self) -> EnvStorage:
        """Get or load the storage."""
        if self._storage is None:
            self._storage = self._load_storage()
        return self._storage
    
    @property
    def crypto(self) -> CryptoManager:
        """Get the crypto manager."""
        if self._crypto is None:
            self._crypto = CryptoManager()
        return self._crypto
    
    def init_project(self, name: str = "default") -> None:
        """Initialize a new EnvSync project.
        
        Args:
            name: Project name
        """
        # Create directories
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.keys_dir.mkdir(parents=True, exist_ok=True)
        
        # Create default config if not exists
        if not self.config_path.exists():
            config = {
                "version": "1.0.0",
                "default_env": "default",
                "auto_sync": {
                    "on_startup": False,
                    "on_change": False,
                    "interval": 0
                },
                "encryption": {
                    "algorithm": "AES-256-GCM",
                    "enabled": True
                },
                "created_at": datetime.now().isoformat()
            }
            self.config_path.write_text(json.dumps(config, indent=2))
        
        # Create storage file
        self.storage_path = self.config_dir / f"{name}.envsync"
        if not self.storage_path.exists():
            storage = EnvStorage()
            self._save_storage(storage)
    
    def _load_storage(self) -> EnvStorage:
        """Load storage from file."""
        if self.storage_path.exists():
            try:
                data = json.loads(self.storage_path.read_text())
                return EnvStorage.from_dict(data)
            except (json.JSONDecodeError, KeyError):
                return EnvStorage()
        return EnvStorage()
    
    def _save_storage(self, storage: Optional[EnvStorage] = None) -> None:
        """Save storage to file."""
        storage = storage or self._storage
        if storage:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            self.storage_path.write_text(json.dumps(storage.to_dict(), indent=2))
    
    def add_entry(self, entry: EnvEntry) -> None:
        """Add a new environment variable entry."""
        self.storage.add_entry(entry)
        self._save_storage()
    
    def has_key(self, key: str, env: str = "default") -> bool:
        """Check if a key exists in an environment."""
        return self.storage.has_key(key, env)
    
    def get_entry(self, key: str, env: str = "default") -> Optional[EnvEntry]:
        """Get an entry by key and environment."""
        return self.storage.get_entry(key, env)
    
    def update_entry(self, key: str, env: str, value: str) -> bool:
        """Update an entry's value."""
        result = self.storage.update_entry(key, env, value)
        if result:
            self._save_storage()
        return result
    
    def remove_entry(self, key: str, env: str = "default") -> bool:
        """Remove an entry."""
        result = self.storage.remove_entry(key, env)
        if result:
            self._save_storage()
        return result
    
    def list_entries(self, env: Optional[str] = None) -> List[EnvEntry]:
        """List all entries, optionally filtered by environment."""
        if env:
            return self.storage.get_entries_by_env(env)
        return self.storage.entries
    
    def export_to_file(self, output_path: str, env: str = "default") -> int:
        """Export variables to a .env file.
        
        Args:
            output_path: Output file path
            env: Environment to export
            
        Returns:
            Number of exported variables
        """
        entries = self.storage.get_entries_by_env(env)
        
        if not entries:
            return 0
        
        lines = [
            f"# EnvSync Export - Environment: {env}",
            f"# Generated at: {datetime.now().isoformat()}",
            ""
        ]
        
        for entry in entries:
            if entry.description:
                lines.append(f"# {entry.description}")
            lines.append(f"{entry.key}={entry.value}")
            lines.append("")
        
        Path(output_path).write_text("\n".join(lines))
        return len(entries)
    
    def import_from_file(self, input_path: str, env: str = "default", force: bool = False) -> tuple:
        """Import variables from a .env file.
        
        Args:
            input_path: Input file path
            env: Environment to import to
            force: Overwrite existing variables
            
        Returns:
            Tuple of (imported_count, skipped_count)
        """
        content = Path(input_path).read_text()
        
        imported = 0
        skipped = 0
        
        for line in content.splitlines():
            line = line.strip()
            
            # Skip comments and empty lines
            if not line or line.startswith("#"):
                continue
            
            # Parse KEY=VALUE
            if "=" in line:
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()
                
                if self.has_key(key, env) and not force:
                    skipped += 1
                    continue
                
                entry = EnvEntry(
                    key=key,
                    value=value,
                    env=env,
                    description=None,
                    created_at=datetime.now().isoformat(),
                    updated_at=datetime.now().isoformat()
                )
                
                self.add_entry(entry)
                imported += 1
        
        return imported, skipped
    
    def generate_key(self, name: str = "default") -> Path:
        """Generate a new encryption key.
        
        Args:
            name: Key name
            
        Returns:
            Path to the key file
        """
        self.keys_dir.mkdir(parents=True, exist_ok=True)
        key_path = self.keys_dir / f"{name}.key"
        
        # Generate a secure random key
        key = secrets.token_hex(32)  # 64 hex characters = 32 bytes
        key_path.write_text(key)
        
        return key_path
    
    def list_keys(self) -> List[str]:
        """List all encryption keys."""
        if not self.keys_dir.exists():
            return []
        
        keys = []
        for path in self.keys_dir.iterdir():
            if path.suffix == ".key":
                keys.append(path.stem)
        
        return sorted(keys)
    
    def remove_key(self, name: str) -> bool:
        """Remove an encryption key."""
        key_path = self.keys_dir / f"{name}.key"
        
        if key_path.exists():
            key_path.unlink()
            return True
        
        return False
    
    def get_stats(self) -> Dict[str, Any]:
        """Get storage statistics."""
        by_env: Dict[str, int] = {}
        
        for entry in self.storage.entries:
            by_env[entry.env] = by_env.get(entry.env, 0) + 1
        
        return {
            "total": len(self.storage.entries),
            "environments": len(by_env),
            "by_env": by_env,
            "keys": len(self.list_keys())
        }
