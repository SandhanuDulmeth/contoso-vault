def count_letters(message : str)->int : 
    count=0
    for v in message:
        if v.isalpha():
            count +=1
    return count;


word=input("message : ")
print(count_letters(word))

