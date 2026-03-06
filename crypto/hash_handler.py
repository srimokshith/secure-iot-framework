"""Hash handler for data integrity verification."""

from Crypto.Hash import SHA256
import hmac
import base64

class HashHandler:
    """Handles hashing for data integrity checks."""
    
    @staticmethod
    def compute_hash(data):
        """Compute SHA256 hash of data."""
        if isinstance(data, str):
            data = data.encode()
        hash_obj = SHA256.new(data)
        return base64.b64encode(hash_obj.digest()).decode()
    
    @staticmethod
    def verify_hash(data, hash_value):
        """Verify data against hash value."""
        computed_hash = HashHandler.compute_hash(data)
        return computed_hash == hash_value
    
    @staticmethod
    def compute_hmac(data, key):
        """Compute HMAC-SHA256 for authentication."""
        if isinstance(data, str):
            data = data.encode()
        if isinstance(key, str):
            key = key.encode()
        h = hmac.new(key, data, 'sha256')
        return base64.b64encode(h.digest()).decode()
    
    @staticmethod
    def verify_hmac(data, key, hmac_value):
        """Verify HMAC-SHA256."""
        computed_hmac = HashHandler.compute_hmac(data, key)
        return computed_hmac == hmac_value
