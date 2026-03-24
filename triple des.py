def encrypt(data, key):
    return (data + key) % 100
def decrypt(data, key):
    return (data - key) % 100
plaintext = 50
key1 = 12
key2 = 23
key3 = 34
step1 = encrypt(plaintext, key1)
step2 = decrypt(step1, key2)
ciphertext = encrypt(step2, key3)
print("Plaintext =", plaintext)
print("Key1 =", key1)
print("Key2 =", key2)
print("Key3 =", key3)
print("Ciphertext =", ciphertext)
