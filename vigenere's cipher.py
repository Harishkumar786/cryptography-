def vigenere_encrypt(message, key):
    message = message.lower()
    key = key.lower()
    
    result = ""
    key_index = 0
    
    for i in range(len(message)):
        m = ord(message[i]) - ord('a')
        k = ord(key[key_index % len(key)]) - ord('a')
        
        # encryption formula
        c = (m + k) % 26
        
        result += chr(c + ord('a'))
        key_index += 1
        
    return result


message = "Gallium"
key = "Ak"

cipher = vigenere_encrypt(message, key)

print("Message =", message)
print("Key =", key)
print("Result =", cipher)
