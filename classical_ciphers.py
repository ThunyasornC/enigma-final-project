"""Classical cipher exercises, Part A."""
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def caesar_encrypt(message, shift):
    result = ""
    for ch in message:
        if ch.isascii() and ch.isalpha():
            index = ALPHABET.index(ch.upper())
            result += ALPHABET[(index + shift) % 26]
        else:
            result += ch
    return result


def caesar_decrypt(message, shift):
    return caesar_encrypt(message, -shift)


def substitute(message, cipher_alphabet):
    result = ""
    for ch in message:
        if ch.isascii() and ch.isalpha():
            result += cipher_alphabet[ALPHABET.index(ch.upper())]
        else:
            result += ch
    return result


def substitute_decrypt(message, cipher_alphabet):
    result = ""
    for ch in message:
        if ch.isascii() and ch.isalpha():
            result += ALPHABET[cipher_alphabet.index(ch.upper())]
        else:
            result += ch
    return result


def vigenere_encrypt(message, key):
    if not key or not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters")
    key = key.upper()
    result = ""
    j = 0
    for ch in message:
        if ch.isascii() and ch.isalpha():
            index = ALPHABET.index(ch.upper())
            shift = ALPHABET.index(key[j % len(key)])
            result += ALPHABET[(index + shift) % 26]
            j += 1
        else:
            result += ch
    return result


def vigenere_decrypt(message, key):
    if not key or not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters")
    key = key.upper()
    result = ""
    j = 0
    for ch in message:
        if ch.isascii() and ch.isalpha():
            index = ALPHABET.index(ch.upper())
            shift = ALPHABET.index(key[j % len(key)])
            result += ALPHABET[(index - shift) % 26]
            j += 1
        else:
            result += ch
    return result


if __name__ == "__main__":
    cipher = "QWERTYUIOPASDFGHJKLZXCVBNM"
    print("Caesar Cipher")
    print("Encrypt:", caesar_encrypt("HELLO", 3))
    print("Decrypt:", caesar_decrypt("KHOOR", 3))
    print("Shift 26:", caesar_encrypt("HELLO", 26))
    print("\nSubstitution Cipher")
    print("Encrypt:", substitute("HELLO", cipher))
    print("Decrypt:", substitute_decrypt("ITSSG", cipher))
    print("\nVigenere Cipher")
    print("Encrypt:", vigenere_encrypt("HELLO", "KEY"))
    print("Decrypt:", vigenere_decrypt("RIJVS", "KEY"))
