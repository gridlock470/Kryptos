import os
import getpass
from crypto import encrypt, decrypt
from database import init_db, info_store, info_get
from utils import password_generator, copy


def run_menu():
    print("1. Add Password" \
          "2. Generate New Password" \
          "3. Exit")
    
    choice = int(input("Select Options from above : "))

    if choice == '1':
        service = input("Enter name: ")
        password = getpass.getpass("Enter password: ")
        Encrypt = encrypt(password, salt)
        info_store(service, encrypt, salt)
        print("Password Saved.")
    
    elif choice == '2':
        length = int(input("Enter password length: "))
        new_pass = password_generator(length)
        print("Password Generated " + new_pass)

        service = input("Enter name: ")

        copy(new_pass)
    else:
        print("Invalid option.")

if __name__ == "__main__":
    init_db()
    run_menu()