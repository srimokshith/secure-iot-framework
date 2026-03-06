"""AES encryption handler for data confidentiality."""

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

class AESHandler:
    """Handles AES encryption for secure data transmission."""
    
    def __init__(self, key_size=256):
        self.key_size = key_size // 8  # Convert bits to bytes
        self.key = None
    
    def generate_key(self):
        """Generate a random AES key."""
        self.key = get_random_bytes(self.key_size)
        return self.key
    
    def set_key(self, key):
        """Set AES key from existing bytes."""
        if len(key) != self.key_size:
            raise ValueError(f"Key must be {self.key_size} bytes")
        self.key = key
    
    def get_key_b64(self):
        """Get key in base64 format for transmission."""
        return base64.b64encode(self.key).decode()
    
    def encrypt(self, plaintext, key=None):
        """Encrypt plaintext using AES-GCM mode."""
        key = key or self.key
        cipher = AES.new(key, AES.MODE_GCM)
        nonce = cipher.nonce
        ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode() if isinstance(plaintext, str) else plaintext)
        return base64.b64encode(nonce + tag + ciphertext).decode()
    
    def decrypt(self, encrypted_data, key=None):
        """Decrypt ciphertext using AES-GCM mode."""
        key = key or self.key
        encrypted_bytes = base64.b64decode(encrypted_data)
        nonce = encrypted_bytes[:16]
        tag = encrypted_bytes[16:32]
        ciphertext = encrypted_bytes[32:]
        
        cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
        return plaintext.decode()
