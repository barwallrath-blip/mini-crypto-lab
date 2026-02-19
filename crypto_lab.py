import hashlib
import os

# XOR encryption function
def xor_cipher(text, key):
    result = ""
    for i in range(len(text)):
        result += chr(ord(text[i]) ^ ord(key[i % len(key)]))
    return result

print("=== XOR SYMMETRIC ENCRYPTION ===")
message = "Attack at dawn!"
key = "secretkey"

encrypted = xor_cipher(message, key)
print("Encrypted:", encrypted)

decrypted = xor_cipher(encrypted, key)
print("Decrypted:", decrypted)

print("\n=== HASHING WITH SHA-256 ===")
password = "password123"
hash_value = hashlib.sha256(password.encode()).hexdigest()
print("Hash:", hash_value)

print("\n=== HASHING WITH SALT ===")
salt = os.urandom(16).hex()
salted_hash = hashlib.sha256((password + salt).encode()).hexdigest()
print("Salt:", salt)
print("Salted Hash:", salted_hash)
