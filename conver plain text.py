import math
def encrypt_columnar(plaintext, key):
    plaintext = plaintext.replace(" ", "").lower()
    col = len(key)
    row = math.ceil(len(plaintext) / col)

    # padding with 'x'
    plaintext += 'x' * (row * col - len(plaintext))

    # create matrix
    matrix = []
    k = 0
    for i in range(row):
        matrix.append(list(plaintext[k:k+col]))
        k += col

    # column order from key
    key_order = sorted(list(key))

    cipher = ""
    for char in key_order:
        col_index = key.index(char)
        for r in matrix:
            cipher += r[col_index]

    return cipher


plaintext = "earth is flat"
key = "yes"

ciphertext = encrypt_columnar(plaintext, key)

print("Plaintext =", plaintext)
print("Key =", key)
print("Ciphertext =", ciphertext)
