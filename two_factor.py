import pyotp

def new_totp_secret():
    return pyotp.random_base32()

def provisioning_uri(username,secret):
    return pyotp.TOTP(secret).provisioning_uri(name=username,issuer_name="Bhavani Secure Vault")

def verify_totp(secret,code):
    return pyotp.TOTP(secret).verify((code or "").strip(),valid_window=1)
