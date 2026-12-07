ALPHABET_SIZE: int = 26

def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    
    if not character.isupper():
        position: int = ord(character) - ord("a")
        shifted_position: int = (
            position + key
        ) % ALPHABET_SIZE
        shifted_character: str = chr(
            ord("a") + shifted_position
        )
    else :
        position: int = ord(character) - ord("A")
        shifted_position: int = (
            position + key
        ) % ALPHABET_SIZE
        shifted_character: str = chr(
            ord("A") + shifted_position
        )

    return shifted_character

def Back_shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    if not character.isupper():
        position: int = ord(character) - ord("a")
        shifted_position: int = (
            position - key
        ) % ALPHABET_SIZE
        shifted_character: str = chr(
            ord("a") + shifted_position
        )
    else :
        position: int = ord(character) - ord("A")
        shifted_position: int = (
            position - key
        ) % ALPHABET_SIZE
        shifted_character: str = chr(
            ord("A") + shifted_position
        )

    return shifted_character

def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)
    
    return ciphertext

def decrypt(message: str, key: int)-> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += Back_shift_char(character, key)
    
    return ciphertext


def printOutput(message: str, key: int) -> str:
    ciphertext: str = encrypt(message, key)
    print("Ciphertext:", ciphertext)
    plaintext: str = decrypt(ciphertext, key)
    print("Plaintext:", plaintext)
    assert plaintext == message



message = input("Message : ");
key : int = int(input("key : "));
printOutput(message,key)

