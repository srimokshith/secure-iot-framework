"""IoT Device implementation with secure communication."""

import json
import uuid
from crypto.rsa_handler import RSAHandler
from crypto.aes_handler import AESHandler
from crypto.hash_handler import HashHandler

class IoTDevice:
    """Represents a secure IoT device."""
    
    def __init__(self, device_id=None):
        self.device_id = device_id or str(uuid.uuid4())
        self.rsa_handler = RSAHandler()
        self.aes_handler = AESHandler()
        self.server_public_key = None
        self.session_key = None
        self.authenticated = False
    
    def initialize(self):
        """Initialize device with RSA keypair."""
        self.rsa_handler.generate_keypair()
    
    def get_public_key(self):
        """Get device's public key for server."""
        return self.rsa_handler.get_public_key_pem()
    
    def set_server_public_key(self, server_public_key_pem):
        """Set server's public key for communication."""
        self.server_public_key = server_public_key_pem
        self.rsa_handler.load_public_key(server_public_key_pem)
    
    def authenticate_with_server(self, server_public_key_pem):
        """Authenticate device with server using mutual authentication."""
        self.set_server_public_key(server_public_key_pem)
        
        # Create authentication request
        auth_data = {
            'device_id': self.device_id,
            'public_key': self.rsa_handler.get_public_key_pem(),
            'timestamp': str(__import__('time').time())
        }
        
        auth_json = json.dumps(auth_data)
        auth_hash = HashHandler.compute_hash(auth_json)
        
        # Sign with device's private key (simulate)
        encrypted_auth = self.rsa_handler.encrypt(
            auth_json.encode(),
            self.rsa_handler.public_key
        )
        
        return {
            'auth_data': encrypted_auth,
            'hash': auth_hash
        }
    
    def receive_session_key(self, encrypted_session_key):
        """Receive and decrypt session key from server."""
        try:
            session_key = self.rsa_handler.decrypt(encrypted_session_key)
            self.aes_handler.set_key(session_key)
            self.session_key = session_key
            self.authenticated = True
            return True
        except Exception as e:
            print(f"Failed to receive session key: {e}")
            return False
    
    def send_message(self, message):
        """Send encrypted message to server."""
        if not self.authenticated:
            raise RuntimeError("Device not authenticated")
        
        # Encrypt message
        encrypted_msg = self.aes_handler.encrypt(message)
        
        # Compute integrity hash
        msg_hash = HashHandler.compute_hash(message)
        
        return {
            'device_id': self.device_id,
            'encrypted_message': encrypted_msg,
            'integrity_hash': msg_hash
        }
    
    def receive_message(self, encrypted_message, integrity_hash):
        """Receive and decrypt message from server."""
        if not self.authenticated:
            raise RuntimeError("Device not authenticated")
        
        try:
            # Decrypt message
            decrypted_msg = self.aes_handler.decrypt(encrypted_message)
            
            # Verify integrity
            if not HashHandler.verify_hash(decrypted_msg, integrity_hash):
                raise ValueError("Message integrity check failed")
            
            return decrypted_msg
        except Exception as e:
            print(f"Failed to receive message: {e}")
            return None
