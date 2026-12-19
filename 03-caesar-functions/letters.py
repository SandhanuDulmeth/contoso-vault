def count_letters(message: str) -> int:
    count: int = 0
    character: str
    for character in message:
        if character.isalpha():
            count += 1
    return count


word: str = input("Message: ")
print("Letters:", count_letters(word))
