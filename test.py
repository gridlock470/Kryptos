from crypto import encrypt, decrypt
import os

password = "ajkdsnlu^&(*yaudh)"
salt = os.urandom(16)
original = "My_First_project"

encrypted = encrypt(original, password, salt)
print("Encrypted")

decrypted = decrypt(encrypted, password, salt)
print("Decrypted")

assert original == decrypted
print("Success")
