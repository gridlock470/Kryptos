import secrets
import string
import pyperclip
import time
import threading

def password_generator(length = 16):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choices(alphabet) for _ in range(length))

def copy(text):
    pyperclip.copy(text)

    def clear():
        time.sleep(15)

        if pyperclip.paste() == text:
            pyperclip.copy("")
            print("Clipboard Cleared.")

    threading.Thread(target = clear, daemon = True).start()
    print("Password Copied. It will auto clear in 15 seconds.")