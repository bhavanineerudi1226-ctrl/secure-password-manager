import base64, hashlib, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def _key(secret):
    if not secret: raise ValueError("VAULT_KEY is not configured")
    return hashlib.sha256(secret.encode("utf-8")).digest()

def encrypt_value(value,secret):
    nonce=os.urandom(12)
    ciphertext=AESGCM(_key(secret)).encrypt(nonce,value.encode("utf-8"),None)
    return base64.urlsafe_b64encode(nonce+ciphertext).decode("ascii")

def decrypt_value(token,secret):
    raw=base64.urlsafe_b64decode(token.encode("ascii"))
    return AESGCM(_key(secret)).decrypt(raw[:12],raw[12:],None).decode("utf-8")
