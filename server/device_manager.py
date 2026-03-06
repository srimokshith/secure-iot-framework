"""Device manager for handling multiple IoT devices."""

class DeviceManager:
    """Manages multiple IoT devices and their sessions."""
    
    def __init__(self, server):
        self.server = server
        self.devices = {}
    
    def add_device(self, device):
        """Add device to manager."""
        self.devices[device.device_id] = device
    
    def authenticate_all_devices(self):
        """Authenticate all registered devices."""
        results = {}
        for device_id, device in self.devices.items():
            auth_request = device.authenticate_with_server(self.server.get_public_key())
            success, session_id = self.server.authenticate_device(
                device_id,
                auth_request['auth_data'],
                auth_request['hash']
            )
            
            if success:
                encrypted_key = self.server.get_encrypted_session_key(device_id)
                device.receive_session_key(encrypted_key)
                results[device_id] = "Authenticated"
            else:
                results[device_id] = f"Failed: {session_id}"
        
        return results
    
    def broadcast_message(self, message):
        """Send message to all authenticated devices."""
        results = {}
        for device_id, device in self.devices.items():
            if device.authenticated:
                msg_data, status = self.server.send_message(device_id, message)
                if msg_data:
                    received = device.receive_message(
                        msg_data['encrypted_message'],
                        msg_data['integrity_hash']
                    )
                    results[device_id] = received
                else:
                    results[device_id] = f"Failed: {status}"
        
        return results
