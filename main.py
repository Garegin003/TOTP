import time
from totp import generate_secret, get_totp_code, verify_totp, provisioning_uri, generate_qr


def main():
    secret = generate_secret()
    print("Secret (base32):", secret)

    uri = provisioning_uri(secret, account_name="user@test.com", issuer_name="TestApp")
    qrfile = "totp_qr.png"
    generate_qr(uri, qrfile)
    print("QR image saved to:", qrfile)
    print("Scan this QR with your authenticator app!")

    input_code = input("Enter the 6-digit code from your app: ")

    verify_totp(secret, input_code)

if __name__ == '__main__':
    main()