
def rail_fence_cipher(text, key):

    
    plain_text = text.replace(" ", "")

    
    rail1 = ""
    rail2 = ""
    rail3 = ""

    
    for i in range(0, len(plain_text), 4):
        rail1 = rail1 + plain_text[i]

    # second rail characters
    for i in range(1, len(plain_text), 2):
        rail2 = rail2 + plain_text[i]

    # third rail characters
    for i in range(2, len(plain_text), 4):
        rail3 = rail3 + plain_text[i]

    # combine rails to form cipher text
    cipher_text = rail1 + "\\" + rail2

    return cipher_text


# main program
text = "hello world"
key = 3

# calling the function
result = rail_fence_cipher(text, key)

# displaying output
print("text =", text)
print("key =", key)
print("cifer text =", result)
