# Advanced Secure Communication Framework for IoT Devices

## Project Overview
A comprehensive security framework for IoT devices implementing cryptographic techniques to ensure secure communication between IoT devices and a central server.

## Key Features
- **RSA Encryption**: Key exchange and device authorization
- **Mutual Authentication**: Prevent unauthorized access and MITM attacks
- **AES Encryption**: Data confidentiality during transmission
- **Dynamic Session Management**: Per-session AES keys to minimize key compromise impact
- **Data Integrity Checks**: Hashing algorithms to detect tampering

## Project Structure
```
secure_iot_framework/
├── server/
│   ├── server.py
│   └── device_manager.py
├── device/
│   ├── device.py
│   └── crypto_utils.py
├── crypto/
│   ├── rsa_handler.py
│   ├── aes_handler.py
│   └── hash_handler.py
├── config/
│   └── config.py
├── tests/
│   └── test_framework.py
└── README.md
```

## Installation
```bash
pip install pycryptodome
```

## Usage
See individual module documentation for detailed usage examples.
