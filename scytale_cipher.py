def encipher(message, rows):
    message = message.upper().replace(" ", "")
    cipher = ""

    for r in range(rows):
        for i in range(r, len(message), rows):
            cipher = cipher + message[i]

    return cipher

def decipher(cipher, rows):
    cols = len(cipher) // rows
    plain = ""

    for c in range(cols):
        for r in range(rows):
            index = r * cols + c
            plain = plain + cipher[index]

    return plain

def main():
    message = input("Enter message: ")
    rows = int(input("Enter number of rows: "))

    coded = encipher(message, rows)
    decoded = decipher(coded, rows)

    print("Encoded message:", coded)
    print("Decoded message:", decoded)

main()
