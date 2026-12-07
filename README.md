# Network and Security Toolbox

A collection of small Python projects and for learning about and implementing various network and security concepts. The examples are independent scripts, not a single installed application.

don't forget the readmes which explain each one.

## What's inside

| Project | What it demonstrates |
| --- | --- |
| [Authentication](Authentication/week_03_authentication.py) | A sample sign-in flow using bcrypt password hashing and a time-based one-time password (TOTP). The demo displays the TOTP in the terminal rather than using an authenticator app. |
| [File integrity](week_04_file_integrity.py) | Compares SHA-256 hashes of sample in-memory files and reports which were added, changed, removed, or unchanged. |
| [Web scan report](week_05_web_report.py) | Sorts fictional web security findings by severity and prints suggested remediations; it does not scan a website. |
| [Service check](week_07_service_check.py) | Opens a temporary TCP service on the local loopback interface and reads its demo banner. It does not scan other hosts. |
| [RSA/AES messaging server](RSA_AES%20Envelope%20Encryption%20Messaging%20Server/readme) | A local client/server exercise demonstrating envelope encryption: AES-CFB encrypts each message, and RSA-OAEP protects the per-message AES key. |
