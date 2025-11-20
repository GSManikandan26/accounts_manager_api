import secrets
from passlib.context import CryptContext

# Declare SECRET KEY directly here
SECRET_KEY = "MY_SUPER_SECRET_KEY_1234567890"

# Password hashing
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)

# Token generation
def create_token(length: int = 32) -> str:
    return secrets.token_hex(length)
