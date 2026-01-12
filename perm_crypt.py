import random

# An easy program that takes a random permutation of the 26 letters and encrypts a text with this.
# It can also decrypt the text knowing the key that encrypted it.

perm = list(range(26))
random.shuffle(perm)

# For example let's say we have 3 letters 0, 1, 2 (A, B, C).
# Perm is 1, 2, 0 so the code is 0 -> 1, 1 -> 2, 2 -> 0,
# i.e. A -> B, B -> C, C -> A.

# range for capital letters: 65 - 90
# range for normal  letters: 97 - 122

# print([chr(i) for i in range(97, 123)])
# print(ord('a'))

NON_ENCRYPTABLE_SYMBOLS = [" ", ",", ".", ";", ":", "-", "_", "\"", "'", "#", "(", ")", "’", "\n"]

def encrypt_text(t: str, perm: list) -> str:
    et = ""
    for char in t:
        if char in NON_ENCRYPTABLE_SYMBOLS or char.isdigit():
            et += char
            continue
        # if char.isupper():
        #     char = chr(ord(char) + 32)
        if char in ["è", "é"]:
            char = "e"
        if char == "ò":
            char = "o"
        if char == "ì":
            char = "i"
        if char == "à":
            char = "a"
        
        # Encryption
        if char.islower():
            et += chr(perm[ord(char) - 97] + 97)
        elif char.isupper():
            et += chr(perm[ord(char) - 65] + 65)
    return et

# text = "Oggi Marcello è andato a scuola"
# print([chr(i + 97) for i in perm])
# print(encrypt_text(text))

def calculate_inverse_perm(perm: list) -> list:
    inv = [0 for _ in perm] # initialize an empty list
    for index, value in enumerate(perm):
        inv[value] = index
    return inv

def decrypt_text(t: str, key: list) -> str:
    # Just encrypt using the inverse permutation
    return encrypt_text(t, calculate_inverse_perm(key))

### encrypt
# file = open("plaintext.txt", "r")
# ofile = open("cyphertext.txt", "w")
# ofile.write(encrypt_text(file.read(), perm))
# file.close()
# ofile.close()
# with open("key.txt", "w") as f:
#     f.write(str(perm))

### decrypt
ofile = open("decyphertext.txt", "w")
file = open("cyphertext.txt", "r")
key = [2, 16, 1, 11, 20, 18, 15, 17, 22, 10, 13, 9, 14, 3, 0, 25, 7, 23, 12, 8, 21, 4, 6, 5, 19, 24]
print(calculate_inverse_perm(key))
ofile.write(decrypt_text(file.read(), key))
# print(perm)
file.close()
ofile.close()