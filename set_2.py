def shift_letter(letter, shift):
    if letter == " ":
        return " "
    letter_position = ord(letter) - ord('A')
    shifted_position = (letter_position + shift) % 26
    shifted_letter = chr(shifted_position + ord('A'))
    return shifted_letter


def caesar_cipher(message, shift):
    result = []
    for char in message:
        if char == " ":
            result.append(" ")
        else:
            letter_position = ord(char) - ord('A')
            shifted_position = (letter_position + shift) % 26
            shifted_letter = chr(shifted_position + ord('A'))
            result.append(shifted_letter)
    return ''.join(result)


def shift_by_letter(letter, letter_shift):
    if letter == " ":
        return " "
    shift = ord(letter_shift) - ord('A')
    letter_position = ord(letter) - ord('A')
    shifted_position = (letter_position + shift) % 26
    shifted_letter = chr(shifted_position + ord('A'))
    return shifted_letter


def vigenere_cipher(message, key):
    result = []
    key_index = 0 

    for char in message:
        if char == " ":
            result.append(" ")
            key_index += 1
        else:
            shift = ord(key[key_index % len(key)]) - ord("A")
            letter_position = ord(char) - ord("A")
            shifted_position = (letter_position + shift) % 26
            shifted_letter = chr(shifted_position + ord("A"))
            result.append(shifted_letter)
            key_index += 1
    return ''.join(result)

def scytale_cipher(message, shift):
    L = len(message)
    if L % shift != 0:
        message += '_' * (shift - (L % shift))
        L = len(message)

    result = []
    for i in range(L):
        index = (i // shift) + (L // shift) * (i % shift)
        result.append(message[index])
    return ''.join(result)


def scytale_decipher(message, shift):
    L = len(message)
    rows = L // shift
    decoded = [''] * L

    for i in range(L):
        j = (i // shift) + (rows * (i % shift))
        decoded[j] = message[i]
    return ''.join(decoded)