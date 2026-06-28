def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - 65 + shift) % 26 + 65)
            else:
                result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


while True:
    print("\n--- Caesar Cipher Program ---")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        message = input("Enter message: ")
        shift = int(input("Enter shift value: "))
        encrypted = encrypt(message, shift)
        print("Encrypted Message:", encrypted)

    elif choice == "2":
        message = input("Enter encrypted message: ")
        shift = int(input("Enter shift value: "))
        decrypted = decrypt(message, shift)
        print("Decrypted Message:", decrypted)

    elif choice == "3":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")
