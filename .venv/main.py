#Author : Gabriel Rodriguez Suarez
#Date : 09/06/2026
#Description : Simple hash function, AES and RSA encryption and password strength checker

from modules.hash import hash_file, verify_integrity
from modules.encryption import aes_ed, rsa_ed
from modules.passwordStrength import check_strength, hash_pwd, verify_pwd
from modules.fernet_encryption import generate_key, encrypt, decrypt
from getpass import getpass
from pathlib import Path

def menu():
    print("\nSelect operation: ")
    print("1. Hash file")
    print("2. Check file integrity")
    print("3. AES Message Encrypt/Decrypt")
    print("4. RSA Encrypt/Decrypt")
    print("5. Password Manager")
    print("6. AES File Encrypt/Decrypt")
    print("0. Exit")

while True:
    menu()
    choice = input("Enter choice: ")
    if choice == "0":
        break
    elif choice == "1":
        file_path = input("Enter file path: ")
        print("\nSHA Hash of file is: ", hash_file(file_path))
    elif choice == "2":
        file_path1 = input("Enter file path 1: ")
        file_path2 = input("Enter file path 2: ")
        print(verify_integrity(file_path1, file_path2))
    elif choice == "3":
        message = input("Enter message: ")
        key, ciphertext, plaintext = aes_ed(message)
        print("\nAES Key: ",key, "\nAES Ciphertext: ", ciphertext, "\nAES Plaintext: ", plaintext)
    elif choice == "4":
        message = input("Enter message: ")
        ciphertext, plaintext = rsa_ed(message)
        print("\nRSA message encrypted: ", ciphertext)
        print("\nRSA message decrypted: ", plaintext)
    elif choice == "5":
        while True:
            password1 = getpass("Enter a password to check strength: ")
            print(check_strength(password1))
            if check_strength(password1).startswith("Weak"):
                print("Choose a stronger password")
            else:
                break
        hashed_password = hash_pwd(password1)
        print("Hashed password: ", hashed_password)
        attempt = getpass("Re-enter password to verify: ")
        print(verify_pwd(attempt, hashed_password))
    elif choice == "6":
        file_path = input("Enter file path: ")
        ed = input("Encrypt(1) or Decrypt(2): ")
        password = getpass("Enter the password for encryption: ")
        key = generate_key(password, load_existing_salt=True)
        p = Path(file_path)
        if ed == "1":
            for f in p.iterdir():
                if f.is_file():
                    encrypt(f, key)
        elif ed == "2":
            for f in p.iterdir():
                if f.is_file():
                    decrypt(f,key)

    else:
        print("Invalid choice")
