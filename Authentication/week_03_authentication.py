import bcrypt
import pyotp


# Register a throwaway password for this lab.
password = input("Create a lab password (at least 12 characters): ")
password_bytes = password.encode("utf-8")
if len(password) < 12 or len(password_bytes) > 72:
    raise SystemExit("Use at least 12 characters and at most 72 UTF-8 bytes.")

# bcrypt generates a salt and stores it as part of the password hash.
stored_hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
authenticator = pyotp.TOTP(pyotp.random_base32())

# Check the password before asking for the second factor.
attempt = input("Enter the lab password to sign in: ").encode("utf-8")
if len(attempt) > 72 or not bcrypt.checkpw(attempt, stored_hash):
    raise SystemExit("Access denied: incorrect password.")

# Simulate the authenticator app by showing its current code.
print("Demo authenticator code:", authenticator.now())
code = input("Enter the code: ").strip()
if authenticator.verify(code, valid_window=1):
    print("Access granted.")
else:
    raise SystemExit("Access denied: incorrect code.")
