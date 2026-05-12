"""
Storage module for EnvSync - Data models and storage management.
"""

from dataclasses import dataclass, field, asdict
from typing import Optional, List, Dict, Any
from datetime import datetime
import json


@dataclass
class EnvEntry:
    """Environment variable entry.
    
    Attributes:
        key: Variable name/key
        value: Variable value
        env: Environment name (dev, staging, prod, etc.)
        description: Optional description
        created_at: Creation timestamp (ISO 8601)
        updated_at: Last update timestamp (ISO 8601)
    """
    key: str
    value: str
    env: str = "default"
    description: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EnvEntry":
        """Create from dictionary."""
        return cls(**data)
    
    def update_value(self, new_value: str) -> None:
        """Update the value and timestamp."""
        self.value = new_value
        self.updated_at = datetime.now().isoformat()


@dataclass
class StorageMetadata:
    """Storage metadata.
    
    Attributes:
        version: Storage format version
        created_at: Creation timestamp
        updated_at: Last update timestamp
    """
    version: str = "1.0.0"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "StorageMetadata":
        """Create from dictionary."""
        return cls(**data)
    
    def touch(self) -> None:
        """Update the timestamp."""
        self.updated_at = datetime.now().isoformat()


@dataclass
class EnvStorage:
    """Storage container for environment variables.
    
    Attributes:
        entries: List of environment variable entries
        metadata: Storage metadata
    """
    entries: List[EnvEntry] = field(default_factory=list)
    metadata: StorageMetadata = field(default_factory=StorageMetadata)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "entries": [entry.to_dict() for entry in self.entries],
            "metadata": self.metadata.to_dict()
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "EnvStorage":
        """Create from dictionary."""
        entries = [EnvEntry.from_dict(e) for e in data.get("entries", [])]
        metadata = StorageMetadata.from_dict(data.get("metadata", {}))
        return cls(entries=entries, metadata=metadata)
    
    def add_entry(self, entry: EnvEntry) -> None:
        """Add a new entry."""
        self.entries.append(entry)
        self.metadata.touch()
    
    def has_key(self, key: str, env: str = "default") -> bool:
        """Check if a key exists in an environment."""
        return any(e.key == key and e.env == env for e in self.entries)
    
    def get_entry(self, key: str, env: str = "default") -> Optional[EnvEntry]:
        """Get an entry by key and environment."""
        for entry in self.entries:
            if entry.key == key and entry.env == env:
                return entry
        return None
    
    def update_entry(self, key: str, env: str, value: str) -> bool:
        """Update an entry's value.
        
        Returns:
            True if entry was found and updated, False otherwise
        """
        entry = self.get_entry(key, env)
        if entry:
            entry.update_value(value)
            self.metadata.touch()
            return True
        return False
    
    def remove_entry(self, key: str, env: str = "default") -> bool:
        """Remove an entry.
        
        Returns:
            True if entry was found and removed, False otherwise
        """
        initial_len = len(self.entries)
        self.entries = [e for e in self.entries if not (e.key == key and e.env == env)]
        
        if len(self.entries) < initial_len:
            self.metadata.touch()
            return True
        return False
    
    def get_entries_by_env(self, env: str) -> List[EnvEntry]:
        """Get all entries for a specific environment."""
        return [e for e in self.entries if e.env == env]
    
    def get_environments(self) -> List[str]:
        """Get all unique environment names."""
        envs = sorted(set(e.env for e in self.entries))
        return envs
    
    def get_stats(self) -> Dict[str, Any]:
        """Get storage statistics."""
        by_env: Dict[str, int] = {}
        for entry in self.entries:
            by_env[entry.env] = by_env.get(entry.env, 0) + 1
        
        return {
            "total": len(self.entries),
            "environments": len(by_env),
            "by_env": by_env
        }
    
    def clear_env(self, env: str) -> int:
        """Clear all entries for an environment.
        
        Returns:
            Number of entries removed
        """
        initial_len = len(self.entries)
        self.entries = [e for e in self.entries if e.env != env]
        removed = initial_len - len(self.entries)
        
        if removed > 0:
            self.metadata.touch()
        
        return removed
    
    def search(self, query: str) -> List[EnvEntry]:
        """Search for entries matching a query.
        
        Args:
            query: Search query (matches key, value, or description)
            
        Returns:
            List of matching entries
        """
        query_lower = query.lower()
        return [
            e for e in self.entries
            if (query_lower in e.key.lower() or
                query_lower in e.value.lower() or
                (e.description and query_lower in e.description.lower()))
        ]
