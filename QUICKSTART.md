# Quick Start Guide

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running Tests

Execute the comprehensive test suite:
```bash
cd tests
python test_framework.py
```

Expected output:
```
==================================================
Advanced Secure IoT Framework - Test Suite
==================================================

=== Testing RSA Encryption ===
✓ RSA encryption/decryption successful

=== Testing AES Encryption ===
✓ AES encryption/decryption successful

=== Testing Hash Integrity ===
✓ Hash computation and verification successful

=== Testing HMAC ===
✓ HMAC computation and verification successful

=== Testing Device Authentication ===
✓ Device authenticated with session ID: <session-id>
✓ Device session key received and configured

=== Testing Secure Communication ===
✓ Device → Server: 'Sensor data: Temperature=25C, Humidity=60%'
✓ Server → Device: 'Configuration update: interval=30s'

=== Testing Multiple Devices ===
✓ Device <id>... authenticated
✓ Device <id>... authenticated
✓ Device <id>... authenticated
✓ Broadcast message sent to 3 devices

=== Testing Integrity Tampering ===
✓ Tampering detected and rejected

==================================================
✓ All tests passed successfully!
==================================================
```

## Running Demonstrations

Execute the demo application:
```bash
python demo.py
```

This will showcase:
1. Single device secure communication
2. Multiple device management
3. Security features (RSA, AES, Hashing)
4. Dynamic session management

## Basic Usage Example

```python
from device.device import IoTDevice
from server.server import IoTServer

# Initialize server
server = IoTServer()
server.initialize()

# Initialize device
device = IoTDevice("SENSOR_001")
device.initialize()

# Register and authenticate
server.register_device(device.device_id, device.get_public_key())
auth_request = device.authenticate_with_server(server.get_public_key())
success, session_id = server.authenticate_device(
    device.device_id,
    auth_request['auth_data'],
    auth_request['hash']
)

# Distribute session key
encrypted_key = server.get_encrypted_session_key(device.device_id)
device.receive_session_key(encrypted_key)

# Send secure message
msg_data = device.send_message("Temperature: 25°C")
received_msg, status = server.receive_message(
    device.device_id,
    msg_data['encrypted_message'],
    msg_data['integrity_hash']
)

print(f"Server received: {received_msg}")
```

## Project Structure

```
secure_iot_framework/
├── crypto/                 # Cryptographic modules
│   ├── rsa_handler.py     # RSA encryption
│   ├── aes_handler.py     # AES encryption
│   └── hash_handler.py    # Hash verification
├── device/                 # IoT device implementation
│   └── device.py
├── server/                 # Central server
│   ├── server.py
│   └── device_manager.py
├── config/                 # Configuration
│   └── config.py
├── tests/                  # Test suite
│   └── test_framework.py
├── demo.py                 # Demonstration
├── requirements.txt        # Dependencies
├── README.md              # Project overview
├── IMPLEMENTATION_GUIDE.md # Detailed documentation
└── QUICKSTART.md          # This file
```

## Key Features

✓ RSA encryption for secure key exchange
✓ AES-GCM encryption for data confidentiality
✓ SHA256 hashing for integrity verification
✓ Mutual authentication between devices and server
✓ Dynamic session management with per-session keys
✓ Support for multiple concurrent devices
✓ Tampering detection
✓ MITM attack prevention

## Configuration

Edit `config/config.py` to customize:
- RSA key size (default: 2048 bits)
- AES key size (default: 256 bits)
- Session timeout (default: 3600 seconds)
- Maximum devices (default: 1000)

## Troubleshooting

### Import errors
Ensure you're running from the project root directory and have installed dependencies:
```bash
pip install -r requirements.txt
```

### Cryptography errors
Make sure pycryptodome is properly installed:
```bash
pip install --upgrade pycryptodome
```

### Test failures
Run tests with verbose output:
```bash
python -u tests/test_framework.py
```

## Next Steps

1. Review `IMPLEMENTATION_GUIDE.md` for detailed architecture
2. Examine `demo.py` for usage examples
3. Study the cryptographic modules in `crypto/`
4. Extend with additional features (certificates, logging, etc.)

## Support

For issues or questions, refer to:
- IMPLEMENTATION_GUIDE.md - Detailed documentation
- Code comments in each module
- Test cases in test_framework.py
