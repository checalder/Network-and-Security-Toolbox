# Network and Security Toolbox

A collection of small Python projects and course exercises for learning about network programming and security concepts. The examples are independent scripts, not a single installed application or production-ready security toolkit.

## What's inside

| Project | What it demonstrates |
| --- | --- |
| [Authentication](Authentication/week_03_authentication.py) | A sample sign-in flow using bcrypt password hashing and a time-based one-time password (TOTP). The demo displays the TOTP in the terminal rather than using an authenticator app. |
| [File integrity](week_04_file_integrity.py) | Compares SHA-256 hashes of sample in-memory files and reports which were added, changed, removed, or unchanged. |
| [Web scan report](week_05_web_report.py) | Sorts fictional web security findings by severity and prints suggested remediations; it does not scan a website. |
| [Service check](week_07_service_check.py) | Opens a temporary TCP service on the local loopback interface and reads its demo banner. It does not scan other hosts. |
| [RSA/AES messaging server](RSA_AES%20Envelope%20Encryption%20Messaging%20Server/readme) | A local client/server exercise demonstrating envelope encryption: AES-CFB encrypts each message, and RSA-OAEP protects the per-message AES key. |

## Requirements

Use Python 3. Install the packages needed by the examples:

```bash
python -m pip install bcrypt pyotp cryptography
```

The authentication script uses `bcrypt` and `pyotp`; the messaging project uses `cryptography`. The other scripts use only the Python standard library.

## Run the examples

Run commands from the repository root unless noted:

```bash
python Authentication/week_03_authentication.py
python week_04_file_integrity.py
python week_05_web_report.py
python week_07_service_check.py
```

The authentication exercise prompts for a lab password and a one-time code. Its code is printed to the terminal for demonstration.

### Run the messaging demo

Open a terminal in the project directory and start the server, then run the client in a second terminal:

```bash
cd "RSA_AES Envelope Encryption Messaging Server"
python server.py
```

```bash
cd "RSA_AES Envelope Encryption Messaging Server"
python client.py
```

The client prompts for messages and sends them to the server on `localhost:65432`. To create a matching RSA key pair for the exercise, run `python "generate rsa keys.py"` in that directory before starting either program. The key-generation script writes an unencrypted private key to `private_key.pem` and replaces any existing key files.

## Security note

These are learning examples, not hardened tools. Do not use them to protect real credentials, messages, or systems. In particular, the messaging demo uses unauthenticated AES-CFB and Python `pickle` over a socket; never unpickle data from an untrusted source. Keep private keys secret, protect them at rest, and do not commit them. Any private key already included in this repository should be treated as exposed and must not be used for real data.
