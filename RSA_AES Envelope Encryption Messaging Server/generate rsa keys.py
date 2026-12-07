# generate_keys.py
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa


# Generate private key
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)

# Save private key
# creates private_key.pem file and writes bytes
with open("private_key.pem", "wb") as f:
    f.write(
        private_key.private_bytes( #the private_bytes method is used to serialize the pem file into bytes
            encoding=serialization.Encoding.PEM, # serialize the private key information in the pem object shape
            format=serialization.PrivateFormat.PKCS8, # that pem file has a private key in PKCS8 format public key cryptography standard 8
            # details the actual meaning of the key data
            encryption_algorithm=serialization.NoEncryption()#you can encrypt the serialized data which holds your key info, however you might need another key to decrypt it not sure how that works
        )
    )

# Save public key
public_key = private_key.public_key()
with open("public_key.pem", "wb") as f:
    f.write(
        public_key.public_bytes(
            encoding=serialization.Encoding.PEM, #write  a pem file
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )
print("✅ Keys saved: private_key.pem, public_key.pem") 