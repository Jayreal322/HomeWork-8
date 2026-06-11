def clean_date(date):
    nums = ""

    for ch in date:
        if ch.isdigit():
            nums = nums + ch

    return nums

def encode(message, date):
    shifts = clean_date(date)
    result = ""

    for i in range(len(message)):
        ch = message[i]

        if ch.isalpha():
            shift = int(shifts[i % len(shifts)])
            base = ord("A")
            letter = ch.upper()
            new_letter = chr((ord(letter) - base + shift) % 26 + base)
            result = result + new_letter
        else:
            result = result + ch

    return result

def decode(message, date):
    shifts = clean_date(date)
    result = ""

    for i in range(len(message)):
        ch = message[i]

        if ch.isalpha():
            shift = int(shifts[i % len(shifts)])
            base = ord("A")
            letter = ch.upper()
            new_letter = chr((ord(letter) - base - shift) % 26 + base)
            result = result + new_letter
        else:
            result = result + ch

    return result

def main():
    message = input("Enter message: ")
    date = input("Enter date, example 5/3/24: ")

    coded = encode(message, date)
    decoded = decode(coded, date)

    print("Encoded message:", coded)
    print("Decoded message:", decoded)

main()
