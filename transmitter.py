import numpy as np
from scipy.io import wavfile

SAMPLE_RATE = 48000
BIT_RATE = 300
SAMPLES_PER_BIT = SAMPLE_RATE // BIT_RATE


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


def bits_to_signal(bits):
    #turn a list of bits into sound samples, one tone per bit.
    t = np.arange(SAMPLES_PER_BIT) / SAMPLE_RATE
    pieces = []
    for bit in bits:
        if bit == 1:
            frequency = 1650
        else:
            frequency = 1850
        tone = 0.3 * np.sin(2*np.pi*frequency*t)
        pieces.append(tone)
    return np.concatenate(pieces)


#print statements for debug
frame = build_frame("hello")
signal = bits_to_signal(frame)
print(len(signal))
wavfile.write("message.wav", SAMPLE_RATE, signal.astype(np.float32))