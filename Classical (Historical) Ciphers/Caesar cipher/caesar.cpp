#include <iostream>
#include <string>

using namespace std;
string caesar_cipher(string plain_text, int shift) {
    string result = "";

    for (char letter : plain_text) {
        if (isalpha(letter)) {
            int shift_amount = shift % 26;
            if (islower(letter)) {
                char base = 'a';
                result += ((letter - base + shift_amount) % 26) + base;

            }
            else {
                char base = 'A';
                result += ((letter - base + shift_amount) % 26) + base;
            }
        }
        else {
            result += letter;
        }
    }
    return result;
}

int main() {
    string plain_text = "Hello World!";
    int shift = 3;

    cout << "Plain text: " << plain_text << endl;
    cout << "Encrypted text: " << caesar_cipher(plain_text, shift) << endl;
    return 0;
}