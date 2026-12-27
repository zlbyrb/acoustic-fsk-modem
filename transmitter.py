
def text_to_bits(text):
    #convert text to a list of bits, 8 per character, highest bit first
    bits = []
    for letter in text:
        number = ord(letter)
        for position in range(7, -1, -1):
            bit = ( number >> position) & 1
            bits.append(bit)
    return bits

print(text_to_bits("Hi"))