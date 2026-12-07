import os
import pickle
import socket

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


# Load recipient's public key
with open("public_key.pem", "rb") as f:
    public_key = serialization.load_pem_public_key(f.read())

while True:#this way messages can be sent continuously without restarting the program
    # Message to send
    message = input("Enter the message to send: ").encode("utf-8")

    # Generate a random AES key and IV
    aes_key = os.urandom(32)  # 256 bits (32bytes) is reserved 
    iv = os.urandom(16) #16 bytes (128 bits) is reserved for the IV. This is the block size for AES.
    #os.urandom creates an array of random bytes suitable for cryptographic use. 


    # Encrypt the message with AES (CFB mode)
    cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))
    encryptor = cipher.encryptor()
    encrypted_message = encryptor.update(message) + encryptor.finalize()

    # Encrypt the AES key with the recipient's RSA public key
    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    # Package the encrypted key, IV, and message
    payload = pickle.dumps((encrypted_key, iv, encrypted_message))

    # Send via socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect(("localhost", 65432))
        s.sendall(payload)

    print("✅ Encrypted message sent!")