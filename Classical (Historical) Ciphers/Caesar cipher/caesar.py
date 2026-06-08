def caesar_cipher(text, shift):
    """
    Encrypts a text using the Caesar cipher.
    
    Args:
        text (str): The text to encrypt.
        shift (int): The number of positions to shift each letter.
    
    Returns:
        str: The encrypted text.
    """

    result = ""

    for char in text:
        if char.isalpha():
            shift_amount = shift % 26
            if char.islower():
                base = ord('a')
            else:
                base = ord('A')

            shifted_char = chr((ord(char) - base + shift_amount) % 26 + base)
            result += shifted_char
        else:
            result += char

    return result

# Example usage:
if __name__ == "__main__":
    plaintext = "Hello, World!"
    shift_value = 3
    encrypted_text = caesar_cipher(plaintext, shift_value)
    print(f"Plaintext: {plaintext}\n")
    print(f"Encrypted Text: {encrypted_text}")