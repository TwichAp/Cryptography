from collections import Counter

def frequency_analysis(ciphertext, return_details=False):
    """
    Try to break a Caesar-style substitution by comparing letter frequencies
    with typical English frequencies.

    Args:
        ciphertext (str): The encrypted text to analyze.
        return_details (bool): If True, also return the best shift and score.

    Returns:
        str: The most likely decrypted text.
        tuple: Optional details when return_details=True.
    """

    english_frequencies = [
        0.08167, 0.01492, 0.02782, 0.04253, 0.12702, 0.02228,
        0.02015, 0.06094, 0.06966, 0.00153, 0.00772, 0.04025,
        0.02406, 0.06749, 0.07507, 0.01929, 0.00095, 0.05987,
        0.06327, 0.09056, 0.02758, 0.00978, 0.02360, 0.00150,
        0.01974, 0.00074
    ]

    letters = [char.upper() for char in ciphertext if char.isalpha()]
    if not letters:
        return "", (0, 0.0) if return_details else ""

    counts = Counter(letters)
    total = len(letters)
    observed = [counts.get(chr(ord('A') + i), 0) / total for i in range(26)]

    best_shift = 0
    best_score = float('-inf')
    best_plaintext = ciphertext

    for shift in range(26):
        plaintext = []
        score = 0.0

        for char in ciphertext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                decrypted = chr((ord(char) - base - shift) % 26 + base)
                plaintext.append(decrypted)
                score += english_frequencies[(ord(decrypted.upper()) - ord('A'))]
            else:
                plaintext.append(char)

        if score > best_score:
            best_score = score
            best_shift = shift
            best_plaintext = "".join(plaintext)

    if return_details:
        return best_plaintext, (best_shift, best_score)
    return best_plaintext
