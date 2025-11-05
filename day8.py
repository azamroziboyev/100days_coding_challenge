alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))

def encrypt(text, shift):
    cipher_text = ""
    for char in text:
        cipher_char =  alphabet[alphabet.index(char) + shift]
        cipher_text += cipher_char
    return  cipher_text

def decode(cipher_text, shift):
    cipher_text = ""
    for char in text:
        cipher_char =  alphabet[alphabet.index(char) - shift]
        cipher_text += cipher_char
    return  cipher_text

if direction == 'encode':
    print(encrypt(text, shift))
elif direction == 'decode':
    print(decode(encrypt(text, shift), shift))

      
        
    
