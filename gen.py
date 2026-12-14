import secrets
import string

def generate_password(length=10):
    chars=string.ascii_letters+string.digits+"!@#$%^&*"
    password="".join(secrets.choice(chars)for _ in range(length))

    return password

print("Ваш пароль", generate_password())