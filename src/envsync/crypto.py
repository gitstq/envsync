"""
Cryptography module for EnvSync - Secure encryption and key management.
"""

import os
import secrets
import hashlib
from pathlib import Path
from typing import Optional, Tuple

# Try to import cryptography, fall back to basic implementation if not available
try:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.backends import default_backend
    HAS_CRYPTOGRAPHY = True
except ImportError:
    HAS_CRYPTOGRAPHY = False


class CryptoManager:
    """Manager for encryption operations.
    
    Provides AES-256-GCM encryption for secure storage of environment variables.
    Falls back to basic hashing if cryptography library is not available.
    """
    
    KEY_SIZE = 32  # 256 bits
    NONCE_SIZE = 12  # 96 bits for GCM
    SALT_SIZE = 16
    
    def __init__(self, key: Optional[bytes] = None):
        """Initialize the crypto manager.
        
        Args:
            key: Optional encryption key (will be generated if not provided)
        """
        self._key = key or secrets.token_bytes(self.KEY_SIZE)
        self._has_crypto = HAS_CRYPTOGRAPHY
    
    @property
    def key(self) -> bytes:
        """Get the encryption key."""
        return self._key
    
    def set_key(self, key: bytes) -> None:
        """Set the encryption key."""
        if len(key) != self.KEY_SIZE:
            raise ValueError(f"Key must be {self.KEY_SIZE} bytes")
        self._key = key
    
    def generate_key(self) -> bytes:
        """Generate a new random encryption key."""
        return secrets.token_bytes(self.KEY_SIZE)
    
    def derive_key_from_password(self, password: str, salt: Optional[bytes] = None) -> Tuple[bytes, bytes]:
        """Derive an encryption key from a password.
        
        Args:
            password: User password
            salt: Optional salt (will be generated if not provided)
            
        Returns:
            Tuple of (key, salt)
        """
        salt = salt or secrets.token_bytes(self.SALT_SIZE)
        
        if self._has_crypto:
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=self.KEY_SIZE,
                salt=salt,
                iterations=100000,
                backend=default_backend()
            )
            key = kdf.derive(password.encode())
        else:
            # Fallback to basic key derivation
            key = hashlib.pbkdf2_hmac(
                'sha256',
                password.encode(),
                salt,
                100000,
                dklen=self.KEY_SIZE
            )
        
        return key, salt
    
    def encrypt(self, plaintext: bytes) -> Tuple[bytes, bytes]:
        """Encrypt data using AES-256-GCM.
        
        Args:
            plaintext: Data to encrypt
            
        Returns:
            Tuple of (ciphertext, nonce)
        """
        nonce = secrets.token_bytes(self.NONCE_SIZE)
        
        if self._has_crypto:
            aesgcm = AESGCM(self._key)
            ciphertext = aesgcm.encrypt(nonce, plaintext, None)
        else:
            # Fallback: XOR with key-derived stream (NOT SECURE, for demo only)
            # In production, always use the cryptography library
            key_stream = hashlib.sha256(self._key + nonce).digest() * (len(plaintext) // 32 + 1)
            ciphertext = bytes(a ^ b for a, b in zip(plaintext, key_stream[:len(plaintext)]))
        
        return ciphertext, nonce
    
    def decrypt(self, ciphertext: bytes, nonce: bytes) -> bytes:
        """Decrypt data using AES-256-GCM.
        
        Args:
            ciphertext: Encrypted data
            nonce: Nonce used for encryption
            
        Returns:
            Decrypted plaintext
        """
        if self._has_crypto:
            aesgcm = AESGCM(self._key)
            plaintext = aesgcm.decrypt(nonce, ciphertext, None)
        else:
            # Fallback: XOR with key-derived stream (NOT SECURE, for demo only)
            key_stream = hashlib.sha256(self._key + nonce).digest() * (len(ciphertext) // 32 + 1)
            plaintext = bytes(a ^ b for a, b in zip(ciphertext, key_stream[:len(ciphertext)]))
        
        return plaintext
    
    def encrypt_string(self, plaintext: str) -> Tuple[str, str]:
        """Encrypt a string and return hex-encoded values.
        
        Args:
            plaintext: String to encrypt
            
        Returns:
            Tuple of (hex_ciphertext, hex_nonce)
        """
        ciphertext, nonce = self.encrypt(plaintext.encode())
        return ciphertext.hex(), nonce.hex()
    
    def decrypt_string(self, hex_ciphertext: str, hex_nonce: str) -> str:
        """Decrypt a hex-encoded string.
        
        Args:
            hex_ciphertext: Hex-encoded ciphertext
            hex_nonce: Hex-encoded nonce
            
        Returns:
            Decrypted string
        """
        ciphertext = bytes.fromhex(hex_ciphertext)
        nonce = bytes.fromhex(hex_nonce)
        return self.decrypt(ciphertext, nonce).decode()
    
    @staticmethod
    def hash_string(input_string: str) -> str:
        """Hash a string using SHA-256.
        
        Args:
            input_string: String to hash
            
        Returns:
            Hex-encoded hash
        """
        return hashlib.sha256(input_string.encode()).hexdigest()
    
    @staticmethod
    def generate_random_hex(length: int = 32) -> str:
        """Generate a random hex string.
        
        Args:
            length: Number of random bytes (output will be 2x this length)
            
        Returns:
            Hex-encoded random string
        """
        return secrets.token_hex(length)


def load_key_from_file(key_path: Path) -> bytes:
    """Load an encryption key from a file.
    
    Args:
        key_path: Path to the key file
        
    Returns:
        Encryption key bytes
    """
    hex_key = key_path.read_text().strip()
    return bytes.fromhex(hex_key)


def save_key_to_file(key: bytes, key_path: Path) -> None:
    """Save an encryption key to a file.
    
    Args:
        key: Encryption key bytes
        key_path: Path to save the key
    """
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.write_text(key.hex())
