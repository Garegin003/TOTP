import pyotp
import time
import qrcode

def generate_secret(length=32):
    return pyotp.random_base32(length=length)

def get_totp_code(secret, for_time=None):
    totp = pyotp.TOTP(secret)
    if for_time is None:
        return totp.now()
    return totp.at(for_time)

def provisioning_uri(secret, account_name, issuer_name):
    totp = pyotp.TOTP(secret)
    return totp.provisioning_uri(name=account_name, issuer_name=issuer_name)

def generate_qr(provisioning_uri, filename):
    img = qrcode.make(provisioning_uri)
    img.save(filename)
    return filename

def verify_totp(secret, code, valid_window=1):
    totp = pyotp.TOTP(secret)
    is_valid = totp.verify(code, valid_window=valid_window)
    print("Verify correct code ->", is_valid)
    return is_valid
