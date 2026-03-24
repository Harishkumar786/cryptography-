p = int(input("Enter value of p: "))
q = int(input("Enter value of q: "))
e = int(input("Enter value of e: "))
plaintext = input("Enter plaintext: ")
n = p * q

phi = (p - 1) * (q - 1)

# Step 3: Find d (private key)
for i in range(1, phi):
    if (e * i) % phi == 1:
        d = i
        break

# Display Keys
print("\nPublic Key (e, n):", (e, n))
print("Private Key (d, n):", (d, n))

# Encryption
cipher = [pow(ord(char), e, n) for char in plaintext]
print("\nCipher Text:", cipher)

# Decryption
decrypted = ''.join([chr(pow(char, d, n)) for char in cipher])
print("Decrypted Text:", decrypted)
