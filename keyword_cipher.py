def make_cipher_alphabet(keyword):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    keyword = keyword.upper()
    cipher = ""

    for ch in keyword:
        if ch not in cipher and ch in alphabet:
            cipher = cipher + ch

    for ch in alphabet:
        if ch not in cipher:
            cipher = cipher + ch

    return cipher

def encode(message, keyword):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher = make_cipher_alphabet(keyword)
    result = ""

    for ch in message.upper():
        if ch in alphabet:
            index = alphabet.find(ch)
            result = result + cipher[index]
        else:
            result = result + ch

    return result

def decode(message, keyword):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    cipher = make_cipher_alphabet(keyword)
    result = ""

    for ch in message.upper():
        if ch in cipher:
            index = cipher.find(ch)
            result = result + alphabet[index]
        else:
            result = result + ch

    return result

def main():
    keyword = input("Enter keyword: ")
    message = input("Enter message: ")

    coded = encode(message, keyword)
    decoded = decode(coded, keyword)

    print("Encoded message:", coded)
    print("Decoded message:", decoded)

main()
