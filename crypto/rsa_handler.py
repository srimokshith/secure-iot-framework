"""RSA encryption handler for key exchange and device authorization."""

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import os

class RSAHandler:
    """Handles RSA encryption for secure key exchange."""
    
    def __init__(self, key_size=2048):
        self.key_size = key_size
        self.private_key = None
        self.public_key = None
    
    def generate_keypair(self):
        """Generate RSA public-private key pair."""
        key = RSA.generate(self.key_size)
        self.private_key = key
        self.public_key = key.publickey()
        return self.public_key, self.private_key
    
    def get_public_key_pem(self):
        """Export public key in PEM format."""
        return self.public_key.export_key().decode()
    
    def get_private_key_pem(self):
        """Export private key in PEM format."""
        return self.private_key.export_key().decode()
    
    def load_public_key(self, pem_key):
        """Load public key from PEM format."""
        self.public_key = RSA.import_key(pem_key)
    
    def load_private_key(self, pem_key):
        """Load private key from PEM format."""
        self.private_key = RSA.import_key(pem_key)
    
    def encrypt(self, data, public_key=None):
        """Encrypt data using RSA public key."""
        key = public_key or self.public_key
        cipher = PKCS1_OAEP.new(key)
        return cipher.encrypt(data)
    
    def decrypt(self, encrypted_data):
        """Decrypt data using RSA private key."""
        cipher = PKCS1_OAEP.new(self.private_key)
        return cipher.decrypt(encrypted_data)
