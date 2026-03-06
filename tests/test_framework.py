"""Test suite for the secure IoT framework."""

import sys
sys.path.insert(0, '..')

from device.device import IoTDevice
from server.server import IoTServer
from server.device_manager import DeviceManager
from crypto.rsa_handler import RSAHandler
from crypto.aes_handler import AESHandler
from crypto.hash_handler import HashHandler

def test_rsa_encryption():
    """Test RSA encryption and decryption."""
    print("\n=== Testing RSA Encryption ===")
    rsa = RSAHandler()
    rsa.generate_keypair()
    
    plaintext = b"Test message for RSA"
    encrypted = rsa.encrypt(plaintext)
    decrypted = rsa.decrypt(encrypted)
    
    assert decrypted == plaintext, "RSA encryption/decryption failed"
    print("✓ RSA encryption/decryption successful")

def test_aes_encryption():
    """Test AES encryption and decryption."""
    print("\n=== Testing AES Encryption ===")
    aes = AESHandler()
    aes.generate_key()
    
    plaintext = "Test message for AES"
    encrypted = aes.encrypt(plaintext)
    decrypted = aes.decrypt(encrypted)
    
    assert decrypted == plaintext, "AES encryption/decryption failed"
    print("✓ AES encryption/decryption successful")

def test_hash_integrity():
    """Test hash computation and verification."""
    print("\n=== Testing Hash Integrity ===")
    data = "Test data for hashing"
    
    hash_value = HashHandler.compute_hash(data)
    verified = HashHandler.verify_hash(data, hash_value)
    
    assert verified, "Hash verification failed"
    print("✓ Hash computation and verification successful")

def test_hmac():
    """Test HMAC computation and verification."""
    print("\n=== Testing HMAC ===")
    data = "Test data for HMAC"
    key = "secret_key"
    
    hmac_value = HashHandler.compute_hmac(data, key)
    verified = HashHandler.verify_hmac(data, key, hmac_value)
    
    assert verified, "HMAC verification failed"
    print("✓ HMAC computation and verification successful")

def test_device_authentication():
    """Test device authentication with server."""
    print("\n=== Testing Device Authentication ===")
    
    # Initialize server
    server = IoTServer()
    server.initialize()
    
    # Initialize device
    device = IoTDevice()
    device.initialize()
    
    # Register device
    server.register_device(device.device_id, device.get_public_key())
    
    # Authenticate device
    auth_request = device.authenticate_with_server(server.get_public_key())
    success, session_id = server.authenticate_device(
        device.device_id,
        auth_request['auth_data'],
        auth_request['hash']
    )
    
    assert success, "Device authentication failed"
    print(f"✓ Device authenticated with session ID: {session_id}")
    
    # Receive session key
    encrypted_key = server.get_encrypted_session_key(device.device_id)
    device.receive_session_key(encrypted_key)
    
    assert device.authenticated, "Device session key setup failed"
    print("✓ Device session key received and configured")

def test_secure_communication():
    """Test secure message exchange between device and server."""
    print("\n=== Testing Secure Communication ===")
    
    # Setup
    server = IoTServer()
    server.initialize()
    
    device = IoTDevice()
    device.initialize()
    
    server.register_device(device.device_id, device.get_public_key())
    auth_request = device.authenticate_with_server(server.get_public_key())
    success, _ = server.authenticate_device(
        device.device_id,
        auth_request['auth_data'],
        auth_request['hash']
    )
    
    encrypted_key = server.get_encrypted_session_key(device.device_id)
    device.receive_session_key(encrypted_key)
    
    # Device sends message to server
    test_message = "Sensor data: Temperature=25C, Humidity=60%"
    msg_data = device.send_message(test_message)
    
    received_msg, status = server.receive_message(
        device.device_id,
        msg_data['encrypted_message'],
        msg_data['integrity_hash']
    )
    
    assert received_msg == test_message, "Message transmission failed"
    print(f"✓ Device → Server: '{test_message}'")
    
    # Server sends message to device
    server_msg = "Configuration update: interval=30s"
    msg_data, _ = server.send_message(device.device_id, server_msg)
    
    received_msg = device.receive_message(
        msg_data['encrypted_message'],
        msg_data['integrity_hash']
    )
    
    assert received_msg == server_msg, "Server message transmission failed"
    print(f"✓ Server → Device: '{server_msg}'")

def test_multiple_devices():
    """Test framework with multiple devices."""
    print("\n=== Testing Multiple Devices ===")
    
    server = IoTServer()
    server.initialize()
    
    manager = DeviceManager(server)
    
    # Create and add devices
    devices = []
    for i in range(3):
        device = IoTDevice()
        device.initialize()
        devices.append(device)
        manager.add_device(device)
    
    # Authenticate all devices
    results = manager.authenticate_all_devices()
    
    for device_id, status in results.items():
        assert status == "Authenticated", f"Device {device_id} authentication failed"
        print(f"✓ Device {device_id[:8]}... authenticated")
    
    # Broadcast message
    broadcast_msg = "System update available"
    results = manager.broadcast_message(broadcast_msg)
    
    for device_id, received_msg in results.items():
        assert received_msg == broadcast_msg, f"Broadcast to {device_id} failed"
    
    print(f"✓ Broadcast message sent to {len(results)} devices")

def test_integrity_tampering():
    """Test that tampering is detected."""
    print("\n=== Testing Tampering Detection ===")
    
    server = IoTServer()
    server.initialize()
    
    device = IoTDevice()
    device.initialize()
    
    server.register_device(device.device_id, device.get_public_key())
    auth_request = device.authenticate_with_server(server.get_public_key())
    success, _ = server.authenticate_device(
        device.device_id,
        auth_request['auth_data'],
        auth_request['hash']
    )
    
    encrypted_key = server.get_encrypted_session_key(device.device_id)
    device.receive_session_key(encrypted_key)
    
    # Send message
    test_message = "Original message"
    msg_data = device.send_message(test_message)
    
    # Tamper with hash
    tampered_hash = "invalid_hash_value"
    
    received_msg, status = server.receive_message(
        device.device_id,
        msg_data['encrypted_message'],
        tampered_hash
    )
    
    assert received_msg is None, "Tampering not detected"
    print("✓ Tampering detected and rejected")

def run_all_tests():
    """Run all tests."""
    print("=" * 50)
    print("Advanced Secure IoT Framework - Test Suite")
    print("=" * 50)
    
    try:
        test_rsa_encryption()
        test_aes_encryption()
        test_hash_integrity()
        test_hmac()
        test_device_authentication()
        test_secure_communication()
        test_multiple_devices()
        test_integrity_tampering()
        
        print("\n" + "=" * 50)
        print("✓ All tests passed successfully!")
        print("=" * 50)
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        return False
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    run_all_tests()
