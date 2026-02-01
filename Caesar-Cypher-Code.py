# A simple Caesar Cypher Program I learnt to Build using FreeCodeCamp

def Cypher(words:str, shift:int, encrypt=True) -> str:
    if not isinstance(shift, int):
        return "Shift must be an integer"

    if shift < 0 or shift >25:
        return "Shift must be a positive integer less than or equal to 25"
    
    if not encrypt:
        shift = -shift
    
    
    
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    numbers = "0123456789"

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    shifted_numbers = numbers[shift:] + numbers[:shift]

    translation_table = str.maketrans(alphabet + alphabet.upper() + numbers, shifted_alphabet + shifted_alphabet.upper() + shifted_numbers)
    return words.translate(translation_table)

def encrypt(words, shift):
    return Cypher(words, shift)

def decrypt(words, shift):
    return Cypher(words, shift, False)

print("Hi, I am Cipher!, I encrypt or decrypt any text you want to keep private")
answer = input("Would you like to encrypt or decrypt a document?,[type 'encrypt' or 'decrypt'] ")

if answer == "encrypt":
    text_to_encrypt = input("What would you like to Encrypt? ")
    shift_value = int(input("How much are we shifting by? "))
    print(encrypt(text_to_encrypt, shift_value))

elif answer == "decrypt":
    text_to_decrypt = input("What would you like to Decrypt ")
    shift_value = int(input("How much are we shifting by? "))
    print(decrypt(text_to_decrypt, shift_value))

else:
    print("You didn't select from the options 'encrypt' or 'decrypt' ")

next = input("There you go! all encrypted for you, would you like to an encrypt another piece of text?[Yes/No] ")
if next == "Yes":
    i = 0
    while i < 100:
        answer = input("Would you like to encrypt or decrypt a document?,[type 'encrypt' or 'decrypt'] ")
        if answer == "encrypt":
            text_to_encrypt = input("What would you like to Encrypt? ")
            shift_value = int(input("How much are we shifting by? "))
            print(encrypt(text_to_encrypt, shift_value))

        elif answer == "decrypt":
            text_to_decrypt = input("What would you like to Decrypt ")
            shift_value = int(input("How much are we shifting by? "))
            print(decrypt(text_to_decrypt, shift_value))

        else:
            print("You didn't select from the options 'encrypt' or 'decrypt' ")
            next = input("There you go! all encrypted for you, would you like to an encrypt another piece of text?[Yes/No] ")  
elif next == "No":
    print("Thank You for using Caesar's Cyphers !")
else:
    print("Come again next time!")
