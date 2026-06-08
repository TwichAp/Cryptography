import time
from caesar import caesar_cipher
import os
import sys

target_dir = os.path.join(os.path.dirname(rf'C:\Cryptography\frequency_analysis_break.py'), '')
sys.path.append(os.path.abspath(target_dir))
from frequency_analysis_break import frequency_analysis

if __name__ == "__main__":
    plaintext = ""
    ciphertext = caesar_cipher(plaintext, 3) 
    start_time = time.time()
    answer = frequency_analysis(ciphertext)
    end_time = time.time()
    print(f"Time taken to break the cipher: {end_time - start_time:.2f} seconds")
    print(f"Answer: {answer}")