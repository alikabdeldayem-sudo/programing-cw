 

def to_binary(text):
#Convert text into binary (8 bits per character)
    return ''.join(format(ord(c), '08b') for c in text)


def from_binary(binary_data):
#Convert binary data back into text
    message = ""
    for i in range(0, len(binary_data), 8):
        byte = binary_data[i:i + 8]
        message += chr(int(byte, 2))
    return message


def encode_message(image_path, message):
#Hide a message inside a BMP image
    with open(image_path, 'rb') as img:
        image_bytes = bytearray(img.read())

# Convert message to binary and add end marker
    binary_message = to_binary(message) + '00000000'

# Check capacity
    max_bits = (len(image_bytes) - 54)
    if len(binary_message) > max_bits:
        print("Error: Message is too long for this image.")
        return
