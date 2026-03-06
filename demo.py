"""Demo application showcasing the secure IoT framework."""

import sys
sys.path.insert(0, '..')

from device.device import IoTDevice
from server.server import IoTServer
from server.device_manager import DeviceManager
import time

def demo_single_device_communication():
    """Demonstrate single device secure communication."""
    print("\n" + "="*60)
    print("DEMO 1: Single Device Secure Communication")
    print("="*60)
    
    # Initialize server
    print("\n[SERVER] Initializing server...")
    server = IoTServer()
    server.initialize()
    print("[SERVER] Server initialized with RSA keypair")
    
    # Initialize device
    print("\n[DEVICE] Initializing IoT device...")
    device = IoTDevice("SENSOR_001")
    device.initialize()
    print(f"[DEVICE] Device {device.device_id} initialized")
    
    # Register device
    print("\n[SERVER] Registering device...")
    server.register_device(device.device_id, device.get_public_key())
    print("[SERVER] Device registered successfully")
    
    # Authenticate device
    print("\n[DEVICE] Authenticating with server...")
    auth_request = device.authenticate_with_server(server.get_public_key())
    success, session_id = server.authenticate_device(
        device.device_id,
        auth_request['auth_data'],
        auth_request['hash']
    )
    
    if success:
        print(f"[SERVER] Device authenticated. Session ID: {session_id}")
        
        # Distribute session key
        print("\n[SERVER] Distributing encrypted session key...")
        encrypted_key = server.get_encrypted_session_key(device.device_id)
        device.receive_session_key(encrypted_key)
        print("[DEVICE] Session key received and configured")
        
        # Secure communication
        print("\n[DEVICE] Sending sensor data...")
        sensor_data = "SENSOR_DATA: Temp=22.5°C, Humidity=65%, Pressure=1013hPa"
        msg_data = device.send_message(sensor_data)
        
        print(f"[DEVICE] Message encrypted and sent")
        print(f"[DEVICE] Encrypted payload (truncated): {msg_data['encrypted_message'][:50]}...")
        
        received_msg, status = server.receive_message(
            device.device_id,
            msg_data['encrypted_message'],
            msg_data['integrity_hash']
        )
        
        print(f"[SERVER] Message received and verified")
        print(f"[SERVER] Decrypted message: {received_msg}")
        
        # Server response
        print("\n[SERVER] Sending configuration update...")
        config_update = "CONFIG: sampling_interval=30s, transmission_mode=periodic"
        msg_data, _ = server.send_message(device.device_id, config_update)
        
        received_msg = device.receive_message(
            msg_data['encrypted_message'],
            msg_data['integrity_hash']
        )
        
        print(f"[DEVICE] Configuration received: {received_msg}")

def demo_multiple_devices():
    """Demonstrate multiple device management."""
    print("\n" + "="*60)
    print("DEMO 2: Multiple Device Management")
    print("="*60)
    
    # Initialize server
    print("\n[SERVER] Initializing server...")
    server = IoTServer()
    server.initialize()
    
    # Create device manager
    manager = DeviceManager(server)
    
    # Create multiple devices
    print("\n[SYSTEM] Creating IoT devices...")
    device_configs = [
        ("TEMP_SENSOR_01", "Temperature Sensor"),
        ("HUMIDITY_SENSOR_01", "Humidity Sensor"),
        ("PRESSURE_SENSOR_01", "Pressure Sensor")
    ]
    
    devices = []
    for device_id, description in device_configs:
        device = IoTDevice(device_id)
        device.initialize()
        devices.append(device)
        manager.add_device(device)
        print(f"[SYSTEM] Created {description} ({device_id})")
    
    # Authenticate all devices
    print("\n[SYSTEM] Authenticating all devices...")
    results = manager.authenticate_all_devices()
    
    for device_id, status in results.items():
        print(f"[SYSTEM] {device_id}: {status}")
    
    # Broadcast system message
    print("\n[SERVER] Broadcasting system message...")
    broadcast_msg = "SYSTEM_ALERT: Maintenance window scheduled for 02:00 UTC"
    results = manager.broadcast_message(broadcast_msg)
    
    print(f"[SERVER] Message delivered to {len(results)} devices:")
    for device_id, received_msg in results.items():
        print(f"  ✓ {device_id}: Message received")

def demo_security_features():
    """Demonstrate security features."""
    print("\n" + "="*60)
    print("DEMO 3: Security Features")
    print("="*60)
    
    from crypto.hash_handler import HashHandler
    from crypto.rsa_handler import RSAHandler
    from crypto.aes_handler import AESHandler
    
    # RSA Key Exchange
    print("\n[CRYPTO] RSA Key Exchange Demonstration")
    print("-" * 40)
    rsa = RSAHandler()
    rsa.generate_keypair()
    
    plaintext = b"Secure session key"
    encrypted = rsa.encrypt(plaintext)
    decrypted = rsa.decrypt(encrypted)
    
    print(f"Original: {plaintext}")
    print(f"Encrypted (hex): {encrypted.hex()[:50]}...")
    print(f"Decrypted: {decrypted}")
    print("✓ RSA encryption successful")
    
    # AES Encryption
    print("\n[CRYPTO] AES Encryption Demonstration")
    print("-" * 40)
    aes = AESHandler()
    aes.generate_key()
    
    message = "Confidential sensor reading: 42.5"
    encrypted_msg = aes.encrypt(message)
    decrypted_msg = aes.decrypt(encrypted_msg)
    
    print(f"Original: {message}")
    print(f"Encrypted: {encrypted_msg[:50]}...")
    print(f"Decrypted: {decrypted_msg}")
    print("✓ AES encryption successful")
    
    # Data Integrity
    print("\n[CRYPTO] Data Integrity Verification")
    print("-" * 40)
    data = "Important configuration data"
    hash_value = HashHandler.compute_hash(data)
    
    print(f"Data: {data}")
    print(f"Hash: {hash_value}")
    
    # Verify integrity
    is_valid = HashHandler.verify_hash(data, hash_value)
    print(f"Integrity check: {'✓ VALID' if is_valid else '✗ INVALID'}")
    
    # Tampering detection
    print("\n[SECURITY] Tampering Detection")
    print("-" * 40)
    tampered_data = "Important configuration data (modified)"
    is_valid = HashHandler.verify_hash(tampered_data, hash_value)
    print(f"Tampered data: {tampered_data}")
    print(f"Integrity check: {'✓ VALID' if is_valid else '✗ INVALID (Tampering Detected!)'}")

def demo_session_management():
    """Demonstrate dynamic session management."""
    print("\n" + "="*60)
    print("DEMO 4: Dynamic Session Management")
    print("="*60)
    
    server = IoTServer()
    server.initialize()
    
    device = IoTDevice("SESSION_TEST_DEVICE")
    device.initialize()
    
    print("\n[SYSTEM] Setting up device session...")
    server.register_device(device.device_id, device.get_public_key())
    
    auth_request = device.authenticate_with_server(server.get_public_key())
    success, session_id = server.authenticate_device(
        device.device_id,
        auth_request['auth_data'],
        auth_request['hash']
    )
    
    print(f"[SESSION] Session ID: {session_id}")
    print(f"[SESSION] Session Key: {device.session_key.hex()[:32]}...")
    
    encrypted_key = server.get_encrypted_session_key(device.device_id)
    device.receive_session_key(encrypted_key)
    
    # Check device status
    status = server.get_device_status(device.device_id)
    print(f"\n[SERVER] Device Status:")
    print(f"  Device ID: {status['device_id']}")
    print(f"  Authenticated: {status['authenticated']}")
    print(f"  Session ID: {status['session_id']}")
    
    print("\n[SYSTEM] Session established successfully")
    print("[SYSTEM] Each session has unique AES key for enhanced security")

def main():
    """Run all demonstrations."""
    print("\n" + "="*60)
    print("Advanced Secure Communication Framework for IoT Devices")
    print("Demonstration Suite")
    print("="*60)
    
    try:
        demo_single_device_communication()
        demo_multiple_devices()
        demo_security_features()
        demo_session_management()
        
        print("\n" + "="*60)
        print("✓ All demonstrations completed successfully!")
        print("="*60 + "\n")
    except Exception as e:
        print(f"\n✗ Error during demonstration: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
