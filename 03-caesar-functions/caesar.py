ALPHABET_SIZE: int = 26


def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    first: str

    if character.isupper():
        first = "A"
    else:
        first = "a"

    position: int = ord(character) - ord(first)
    shifted: int = (position + key) % ALPHABET_SIZE
    return chr(ord(first) + shifted)


def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
        
    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


message: str = input("Message: ")
key: int = int(input("Key: "))

ciphertext: str = encrypt(message, key)
print("Ciphertext:", ciphertext)

plaintext: str = decrypt(ciphertext, key)
print("Plaintext:", plaintext)

assert plaintext == message
