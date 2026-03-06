"""Server implementation for managing IoT devices."""

import json
import uuid
from crypto.rsa_handler import RSAHandler
from crypto.aes_handler import AESHandler
from crypto.hash_handler import HashHandler

class IoTServer:
    """Central server for managing secure IoT device communication."""
    
    def __init__(self):
        self.rsa_handler = RSAHandler()
        self.connected_devices = {}
        self.device_sessions = {}
    
    def initialize(self):
        """Initialize server with RSA keypair."""
        self.rsa_handler.generate_keypair()
    
    def get_public_key(self):
        """Get server's public key for devices."""
        return self.rsa_handler.get_public_key_pem()
    
    def register_device(self, device_id, device_public_key_pem):
        """Register a new device with the server."""
        self.connected_devices[device_id] = {
            'public_key': device_public_key_pem,
            'authenticated': False,
            'session_id': None
        }
        return True
    
    def authenticate_device(self, device_id, auth_data, auth_hash):
        """Authenticate device using mutual authentication."""
        if device_id not in self.connected_devices:
            return False, "Device not registered"
        
        try:
            # Decrypt authentication data
            device_rsa = RSAHandler()
            device_rsa.load_public_key(self.connected_devices[device_id]['public_key'])
            
            # Verify hash
            auth_json = auth_data.decode() if isinstance(auth_data, bytes) else auth_data
            if not HashHandler.verify_hash(auth_json, auth_hash):
                return False, "Authentication hash verification failed"
            
            # Create session
            session_id = str(uuid.uuid4())
            session_key = AESHandler().generate_key()
            
            self.device_sessions[device_id] = {
                'session_id': session_id,
                'session_key': session_key,
                'authenticated': True
            }
            
            self.connected_devices[device_id]['authenticated'] = True
            self.connected_devices[device_id]['session_id'] = session_id
            
            return True, session_id
        except Exception as e:
            return False, str(e)
    
    def get_encrypted_session_key(self, device_id):
        """Get encrypted session key for device."""
        if device_id not in self.device_sessions:
            return None
        
        session_key = self.device_sessions[device_id]['session_key']
        device_public_key_pem = self.connected_devices[device_id]['public_key']
        
        device_rsa = RSAHandler()
        device_rsa.load_public_key(device_public_key_pem)
        
        encrypted_key = device_rsa.encrypt(session_key)
        return encrypted_key
    
    def receive_message(self, device_id, encrypted_message, integrity_hash):
        """Receive and verify message from device."""
        if device_id not in self.device_sessions:
            return None, "Device not authenticated"
        
        try:
            session_key = self.device_sessions[device_id]['session_key']
            aes_handler = AESHandler()
            aes_handler.set_key(session_key)
            
            # Decrypt message
            decrypted_msg = aes_handler.decrypt(encrypted_message)
            
            # Verify integrity
            if not HashHandler.verify_hash(decrypted_msg, integrity_hash):
                return None, "Message integrity check failed"
            
            return decrypted_msg, "Success"
        except Exception as e:
            return None, str(e)
    
    def send_message(self, device_id, message):
        """Send encrypted message to device."""
        if device_id not in self.device_sessions:
            return None, "Device not authenticated"
        
        try:
            session_key = self.device_sessions[device_id]['session_key']
            aes_handler = AESHandler()
            aes_handler.set_key(session_key)
            
            # Encrypt message
            encrypted_msg = aes_handler.encrypt(message)
            
            # Compute integrity hash
            msg_hash = HashHandler.compute_hash(message)
            
            return {
                'encrypted_message': encrypted_msg,
                'integrity_hash': msg_hash
            }, "Success"
        except Exception as e:
            return None, str(e)
    
    def get_device_status(self, device_id):
        """Get authentication status of device."""
        if device_id not in self.connected_devices:
            return None
        
        return {
            'device_id': device_id,
            'authenticated': self.connected_devices[device_id]['authenticated'],
            'session_id': self.connected_devices[device_id]['session_id']
        }
