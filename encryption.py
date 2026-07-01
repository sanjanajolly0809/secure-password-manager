from cryptography.fernet import Fernet

with open("secret.key", "rb") as file:
    key = file.read()

fernet = Fernet(key)

def encrypt_password(password):
    return fernet.encrypt(password.encode())

def decrypt_password(encrypted_password):
    return fernet.decrypt(encrypted_password).decode()