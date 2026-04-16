import base64


SECRET_KEY = "SYNTEC"

def encode_password(password):
   
    encoded_chars = []
    for i in range(len(password)):
        key_c = SECRET_KEY[i % len(SECRET_KEY)]
        encoded_c = chr(ord(password[i]) ^ ord(key_c))
        encoded_chars.append(encoded_c)
    return base64.urlsafe_b64encode("".join(encoded_chars).encode()).decode()

def decode_password(encoded_password):
  
    decoded_chars = []
    encoded_password = base64.urlsafe_b64decode(encoded_password).decode()
    for i in range(len(encoded_password)):
        key_c = SECRET_KEY[i % len(SECRET_KEY)]
        decoded_c = chr(ord(encoded_password[i]) ^ ord(key_c))
        decoded_chars.append(decoded_c)
    return "".join(decoded_chars)


passwords = {}

def main():
    print("--- Syntecxhub Password Manager ---")
    master_pass = input("Set/Enter Master Password: ")
    
    if master_pass != "admin123": 
        print("Wrong Master Password! Access Denied.")
        return

    while True:
        print("\n1. Add Password\n2. Retrieve Password\n3. Exit")
        choice = input("Enter Choice: ")

        if choice == "1":
            site = input("Enter Website/App name: ")
            pwd = input("Enter Password: ")
            passwords[site] = encode_password(pwd)
            print(f"Success: {site} ka password encrypt karke save kar diya gaya!")

        elif choice == "2":
            site = input("Enter Website name to search: ")
            if site in passwords:
                encrypted_pwd = passwords[site]
                decrypted_pwd = decode_password(encrypted_pwd)
                print(f"Encrypted Version: {encrypted_pwd}")
                print(f"Actual Password: {decrypted_pwd}")
            else:
                print("No record found!")

        elif choice == "3":
            print("Exiting... Happy Coding!")
            break

if __name__ == "__main__":
    main()
