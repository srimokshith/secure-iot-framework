# Project Index - Advanced Secure Communication Framework for IoT Devices

## 📋 Documentation Files

### Getting Started
- **[README.md](README.md)** - Project overview and key features
- **[QUICKSTART.md](QUICKSTART.md)** - Quick start guide with installation and usage examples
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Comprehensive project summary and statistics
- **[IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md)** - Detailed architecture and design documentation

---

## 🔐 Cryptographic Modules (`crypto/`)

### Core Cryptography
- **[crypto/rsa_handler.py](crypto/rsa_handler.py)** - RSA encryption (2048-bit)
  - Key pair generation
  - Public/private key management
  - RSA encryption and decryption
  - PEM format support

- **[crypto/aes_handler.py](crypto/aes_handler.py)** - AES encryption (256-bit, GCM mode)
  - Key generation and management
  - AES-GCM authenticated encryption
  - Nonce-based encryption
  - Base64 encoding for transmission

- **[crypto/hash_handler.py](crypto/hash_handler.py)** - Hash and HMAC operations
  - SHA256 hash computation
  - Hash verification
  - HMAC-SHA256 authentication
  - Tampering detection

- **[crypto/__init__.py](crypto/__init__.py)** - Module initialization

---

## 📱 Device Implementation (`device/`)

- **[device/device.py](device/device.py)** - IoT Device class
  - Device initialization
  - RSA keypair generation
  - Server authentication
  - Session key management
  - Secure message sending/receiving
  - Message integrity verification

- **[device/__init__.py](device/__init__.py)** - Module initialization

---

## 🖥️ Server Implementation (`server/`)

- **[server/server.py](server/server.py)** - Central IoT Server class
  - Device registration
  - Mutual authentication
  - Session management
  - Encrypted message routing
  - Device status tracking

- **[server/device_manager.py](server/device_manager.py)** - Device Manager class
  - Multiple device management
  - Batch authentication
  - Broadcast messaging
  - Device lifecycle management

- **[server/__init__.py](server/__init__.py)** - Module initialization

---

## ⚙️ Configuration (`config/`)

- **[config/config.py](config/config.py)** - Framework configuration
  - RSA key size (2048 bits)
  - AES key size (256 bits)
  - Hash algorithm (SHA256)
  - Session timeout settings
  - Device limits

- **[config/__init__.py](config/__init__.py)** - Module initialization

---

## 🧪 Testing & Demonstration

### Test Suite
- **[tests/test_framework.py](tests/test_framework.py)** - Comprehensive test suite
  - RSA encryption tests
  - AES encryption tests
  - Hash integrity tests
  - HMAC tests
  - Device authentication tests
  - Secure communication tests
  - Multiple device tests
  - Tampering detection tests

- **[tests/__init__.py](tests/__init__.py)** - Module initialization

### Demonstration
- **[demo.py](demo.py)** - Interactive demonstration application
  - Single device communication demo
  - Multiple device management demo
  - Security features showcase
  - Session management demo

---

## 📦 Dependencies

- **[requirements.txt](requirements.txt)** - Python package dependencies
  - pycryptodome (3.18.0)

---

## 🏗️ Project Structure

```
secure_iot_framework/
├── 📄 Documentation
│   ├── README.md                    # Project overview
│   ├── QUICKSTART.md               # Quick start guide
│   ├── PROJECT_SUMMARY.md          # Comprehensive summary
│   ├── IMPLEMENTATION_GUIDE.md     # Detailed documentation
│   └── INDEX.md                    # This file
│
├── 🔐 Cryptography (crypto/)
│   ├── rsa_handler.py              # RSA encryption
│   ├── aes_handler.py              # AES encryption
│   ├── hash_handler.py             # Hash & HMAC
│   └── __init__.py
│
├── 📱 Device (device/)
│   ├── device.py                   # IoT Device class
│   └── __init__.py
│
├── 🖥️ Server (server/)
│   ├── server.py                   # Central Server
│   ├── device_manager.py           # Device Manager
│   └── __init__.py
│
├── ⚙️ Configuration (config/)
│   ├── config.py                   # Settings
│   └── __init__.py
│
├── 🧪 Testing (tests/)
│   ├── test_framework.py           # Test suite
│   └── __init__.py
│
├── 🎯 Demo & Setup
│   ├── demo.py                     # Demonstration
│   └── requirements.txt            # Dependencies
```

---

## 🚀 Quick Navigation

### For First-Time Users
1. Start with [README.md](README.md) for overview
2. Follow [QUICKSTART.md](QUICKSTART.md) for setup
3. Run `python demo.py` to see it in action
4. Review [tests/test_framework.py](tests/test_framework.py) for usage examples

### For Developers
1. Read [IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md) for architecture
2. Study cryptographic modules in `crypto/`
3. Review device and server implementations
4. Examine test cases for integration patterns

### For Integration
1. Check [QUICKSTART.md](QUICKSTART.md) for basic usage
2. Review [device/device.py](device/device.py) for device API
3. Review [server/server.py](server/server.py) for server API
4. Use [demo.py](demo.py) as reference implementation

---

## 📊 Key Features

✓ **RSA Encryption** - 2048-bit key exchange
✓ **AES Encryption** - 256-bit GCM mode
✓ **SHA256 Hashing** - Data integrity verification
✓ **Mutual Authentication** - Device and server verification
✓ **Dynamic Sessions** - Per-session unique keys
✓ **Tampering Detection** - Integrity checks
✓ **MITM Prevention** - Secure authentication
✓ **Multi-Device Support** - Concurrent device management

---

## 🔍 File Statistics

| Category | Count |
|----------|-------|
| Python Modules | 12 |
| Documentation Files | 5 |
| Test Cases | 8 |
| Cryptographic Algorithms | 3 |
| Total Lines of Code | ~1,500 |

---

## 🎯 Usage Examples

### Basic Device Communication
```python
from device.device import IoTDevice
from server.server import IoTServer

# Initialize
server = IoTServer()
server.initialize()

device = IoTDevice("SENSOR_001")
device.initialize()

# Authenticate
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

# Send message
msg_data = device.send_message("Temperature: 25°C")
received_msg, status = server.receive_message(
    device.device_id,
    msg_data['encrypted_message'],
    msg_data['integrity_hash']
)
```

### Multiple Device Management
```python
from server.device_manager import DeviceManager

manager = DeviceManager(server)

# Add devices
for i in range(3):
    device = IoTDevice(f"DEVICE_{i}")
    device.initialize()
    manager.add_device(device)

# Authenticate all
results = manager.authenticate_all_devices()

# Broadcast message
results = manager.broadcast_message("System update available")
```

---

## 🔧 Configuration

Edit `config/config.py` to customize:
- RSA key size
- AES key size
- Session timeout
- Maximum devices
- Device timeout

---

## 📝 Running Tests

```bash
cd tests
python test_framework.py
```

Expected: All 8 tests pass ✓

---

## 🎬 Running Demonstrations

```bash
python demo.py
```

Shows:
1. Single device communication
2. Multiple device management
3. Security features
4. Session management

---

## 📚 Additional Resources

- **Cryptography**: See `crypto/` modules for implementation details
- **Device API**: See `device/device.py` for device methods
- **Server API**: See `server/server.py` for server methods
- **Examples**: See `demo.py` for usage patterns
- **Tests**: See `tests/test_framework.py` for integration examples

---

## ✅ Project Status

- ✓ All cryptographic modules implemented
- ✓ Device and server classes complete
- ✓ All 8 test cases passing
- ✓ Comprehensive documentation
- ✓ Working demonstrations
- ✓ Production-ready code

---

## 📞 Support

For questions or issues:
1. Check [QUICKSTART.md](QUICKSTART.md) for common issues
2. Review [IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md) for architecture
3. Examine test cases in [tests/test_framework.py](tests/test_framework.py)
4. Review code comments in each module

---

**Last Updated**: March 6, 2026
**Status**: Complete ✓
