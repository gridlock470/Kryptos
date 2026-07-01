import os
import base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.fernet import Fernet

Salt_size = 16
Iterations = 480000

def key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
                         algorithm = hashes.SHA256(),
                         length = 32,
                         salt = salt,
                         iterations = Iterations,
                    )
       
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def encrypt(data: str, password: str, salt: bytes) -> bytes:
    encryption_key = key(password, salt)
    f = Fernet(encryption_key)
    return f.encrypt(data.encode())

def decrypt(encrypted: bytes, password: str, salt: bytes) -> str:   
    encryption_key = key(password, salt)
    f = Fernet(encryption_key)
    return f.decrypt(encrypted).decode()
