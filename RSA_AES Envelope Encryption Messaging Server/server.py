import pickle
# pickle serializes and deserializes python objects. it converts a python object into a byte stream and vice versa. it is used to save the state of an object or to send it over a network.
import socket
# sockets represent endpoints in a network communication. they are more abstract than an address and a port, they implement them but are ultimately a programming interface for network communication. 
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes




with open("private_key.pem", "rb") as f:
    private_key = serialization.load_pem_private_key(f.read(), password=None)

while True:#this way messages can be sent continuously without restarting the program

    # the socket module provides a way to create network connections. It allows you to create sockets, bind them to addresses, listen for incoming connections, and send/receive data over the network. 
    # socket supports pythons "context amanager" syntax to automatically close the socket when done (with... as...).
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s: # socket.socket receives an argument that specifies the address family (adressfamilt internet) and socket type. AF_INET is the address family for IPv4, and SOCK_STREAM is the socket type for TCP.
        s.bind(("localhost", 65432))
        
        
        s.listen()
        print("Waiting for connection...") # this is quite straightforward. binds the soccket object to an actual port and ipaddress

        conn, addr = s.accept() # The .accept() method blocks execution and waits for an incoming connection. When a client connects, 
        # it returns a new socket object representing the connection and a tuple holding the address of the client. The tuple will contain (host, port) for IPv4 connections.   
        
        with conn:# we are now using the connector's socket object to receive data. the connection is closed when the with block ends
            print(f"Connected by {addr}")
            data = b""# creating data variable holding bytes

            while True:# constantly loop this process
            
                chunk = conn.recv(4096)# Receive data from the socket. The return value is a pair bytes representing the data received. 
                # The maximum amount of data to be received at once is specified by bufsize. A returned empty bytes object indicates that the client has disconnected.
                
                if not chunk:#if chunk is empty, break the loop
                    break
                data += chunk




    # Unpack payload
    encrypted_key, iv, encrypted_message = pickle.loads(data)
    # the data is three objects that have been serialized using pickle. 
    # The pickle.loads() function deserializes the data and returns a tuple containing the three objects
    # the encrypted AES key, the initialization vector (IV), and the encrypted message.
    # the IV is a public starting value that makes encryption produce different ciphertexts for the same message and key.



    # Decrypt the AES key with the RSA private key
    # the private key object has been serialized with pickle from our rsa script
    # the private key is used to decrypt the encrypted AES key, which is then used to decrypt the message.
    # we have implemented a form of hybrid encryption called envelope encryption (used in pgp and other secure messaging protocols).
    # the sender encrypts the message with an AES key, then encrypts that AES key with the recipient’s RSA public key. 
    # the recipient uses the matching RSA private key to recover the AES key, which then decrypts the message.

    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(# OAEP encodes that same AES key with randomness, and RSA encrypts the encoded block with the recipient’s public key.
            # padding is added to the encrypted aes key to ensure that each encrypted aes key has a different cipher text even if the same aes key is used. 
            # OAEP is a padding scheme that uses a hash function to generate a random value that is combined with the plaintext before encryption.
            mgf=padding.MGF1(algorithm=hashes.SHA256()),# the function by which the padding is applied needs more investigation but for the our purposes 
            # it is enough to know that the padding is applied to the encrypted aes key to ensure that each encrypted aes key has a different cipher text even if the same aes key is used.
            algorithm=hashes.SHA256(),
            label=None
        )
    )



    # Decrypt the message with AES
    cipher = Cipher(algorithms.AES(aes_key), modes.CFB(iv))#creates a cipher object from the key and iv. 
    #rememeber that the iv is public and is sent along with the encrypted message. 
    #the iv is used scrambled the aes key to produce a different cipher text for the same message and key. 
    #the iv is not secret and can be sent along with the encrypted message. it is needed here to correctly decrypt the cipher text.
    decryptor = cipher.decryptor()#can now decrypt any message that was encrypted with the same aes key and iv. it is a way to modularize the decryption process.
    message = decryptor.update(encrypted_message) + decryptor.finalize()#odd syntax 

    print("Decrypted message:", message.decode())