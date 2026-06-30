import getpass

def password():
    Password = getpass.getpass("Enter your Master Password: ")

    if len(Password) < 12:
        print("Weak Password.")
        return None
    return Password

if __name__ == "__main__":
    Password = password()
    if Password:
        print("Password Accepted.")