def locate_letter(board, letter):
    letter = letter.upper()

    if letter == "Z":
        letter = "Y"

    for row in range(len(board)):
        for col in range(len(board[row])):
            if board[row][col] == letter:
                return str(row) + str(col)

def encrypt(message, board):
    cipher = ""

    for ch in message.upper():
        if ch.isalpha():
            cipher = cipher + locate_letter(board, ch) + " "

    return cipher

def decrypt(cipher, board):
    plain = ""
    parts = cipher.split()

    for code in parts:
        row = int(code[0])
        col = int(code[1])
        plain = plain + board[row][col]

    return plain

def main():
    board = [
        ["A", "B", "C", "D", "E"],
        ["F", "G", "H", "I", "J"],
        ["K", "L", "M", "N", "O"],
        ["P", "Q", "R", "S", "T"],
        ["U", "V", "W", "X", "Y"]
    ]

    message = input("Enter message: ")

    coded = encrypt(message, board)
    decoded = decrypt(coded, board)

    print("Encrypted message:", coded)
    print("Decrypted message:", decoded)

main()
