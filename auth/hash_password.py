from passlib.context import CryptContext



#pwd_context = CryptContext(schemes=["pbkdf2_sha256"], pbkdf2_sha256__default_rounds=30000,  deprecated="auto")
pwd_context = CryptContext(schemes=["argon2"],  deprecated="auto")

class HashPassword:
    def create_hash(self, password: str):
        return pwd_context.hash(password)


    def verify_hash(self, plain_password: str, hashed_password: str):
        return pwd_context.verify(plain_password, hashed_password)


