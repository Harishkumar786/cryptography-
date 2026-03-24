p = 61
q = 53

n = p * q
phi = (p-1) * (q-1)

e = 17
d = 2753

print("Public Key (e,n):", (e, n))
print("Private Key (d,n):", (d, n))

m = 65
print("Original Message:", m)

# Encryption
c = (m ** e) % n
print("Encrypted Message:", c)

# Decryption
m1 = (c ** d) % n
print("Decrypted Message:", m1)
