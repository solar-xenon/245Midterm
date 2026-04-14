import hashlib
from cryptography.fernet import Fernet
import os

#1 hash data
def sha256_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

#2 make key
def generate_key() -> bytes:
    return Fernet.generate_key()

#3 encrypt
def encrypt_data(key: bytes, data: bytes) -> bytes:
    return Fernet(key).encrypt(data)

#4 decrypt
def decrypt_data(key: bytes, token: bytes) -> bytes:
    return Fernet(key).decrypt(token)

#5 get input
def get_user_input() -> bytes:
    print("1) type message")
    print("2) use file")
    choice = input("> ")

    if choice == "1":
        return input("message: ").encode()
    elif choice == "2":
        path = input("file path: ")
        with open(path, "rb") as f:
            return f.read()
    else:
        raise ValueError("bad choice")

def main():
    print("=== CIA Demo ===")

    #6 read data
    data = get_user_input()

    #7 hash original
    h1 = sha256_hash(data)
    print("hash1:", h1)

    #8 make key
    key = generate_key()
    print("key:", key.decode())

    #9 encrypt
    enc = encrypt_data(key, data)
    print("encrypted:", enc[:40], "...")

    #10 decrypt
    dec = decrypt_data(key, enc)

    #11 hash decrypted
    h2 = sha256_hash(dec)
    print("hash2:", h2)

    #12 compare
    if h1 == h2:
        print("OK integrity good")
    else:
        print("FAIL integrity bad")

    #13 show text if possible
    try:
        print("decrypted text:", dec.decode())
    except:
        print("binary file, no text")

if __name__ == "__main__":
    main()
