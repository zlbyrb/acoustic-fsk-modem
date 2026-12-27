
preamble = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
ending = [1]*16






def text_to_bits(text):
    #convert text to a list of bits, 8 per character, highest bit first
    bits = []
    for letter in text:
        number = ord(letter)
        for position in range(7, -1, -1):
            bit = ( number >> position) & 1
            bits.append(bit)
    return bits

def build_frame(text):
    #returns the preamble, the text (message bits), and the ending as one list
    message_bits = preamble + text_to_bits(text) + ending
    return message_bits


#print statements for debug
frame = build_frame("Hi")
print(frame)
print(len(frame))