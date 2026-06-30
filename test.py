from crypto import encrypt, decrypt
import os

password = "ajkdsnlu^&(*yaudh)"
salt = os.urandom(16)
original = "My_First_project"

encrypted = encrypt(original, password, salt)
print("Encrypted")

decrypt = decrypt(encrypt, password, salt)
print("Decrypted")

assert original == decrypt
print("Success")