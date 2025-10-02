try:
    from HammingHelper import HammingHelper
except ModuleNotFoundError:
    print("HammingHelper.py is not found.")
    pass

class DeepEmoji:
    def __init__(self):
        self.alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','_','_','_','_','_','_']

    def line_to_binary(self, line, emoji1, emoji2):
        # converts all the emojis in the line into either 0 or 1
        final_line = ""
        for emoji in line:
            if emoji == emoji1:
                final_line = final_line + '1'
            else:
                final_line = final_line + '0'
        return final_line

    def assign_num(self, line):
        emoji1 = 0
        emoji2 = 0
        # ensures this works regardless of which emojis are used
        emoji1 = line[0]
        for emoji in line:
            if emoji != emoji1:
                emoji2 = emoji
                break
        return emoji1, emoji2

    def emoji_to_binary(self, file_name):
        for i in range(len(emojis)):
            emoji1, emoji2 = self.assign_num(emojis[i])
            # print(emoji1, emoji2)
            if i%2==0:
                emojis[i]=self.line_to_binary(emojis[i], emoji1, emoji2)
            else:
                emojis[i]=self.line_to_binary(emojis[i], emoji2, emoji1)
        # print(emojis)
        return emojis

    def decode(self, file_name:str, h):
        """
        Decodes a secret message from an emoji-encoded file.

        Args:
            file_name (str): The path to the file containing the emoji-encoded message.

        Returns:
            str: The decoded secret message.
        """
        messages = self.emoji_to_binary(file_name)
        # print(messages)
        code = ""
        sequence = ""
        for line in messages:
            # print(h.correct(line))
            if not line == h.correct(line):
                wrong_index = h.bin_to_dec(h.syndrome(line))
                sequence = sequence + line[wrong_index-1]
        # print("sequence: " + sequence)

        short = ""
        for i in range(0,len(sequence),5):
            short=sequence[i:i+5]
            # print(short)
            letter = self.alphabet[h.bin_to_dec(short)]
            code = code + letter
        # print(code)
        return code

if __name__ == '__main__':

    deep = DeepEmoji()
    # encrypted_file_name = "F.txt"
    # encrypted_file_name = "hello_world.txt"
    encrypted_file_name = "mystery4.txt"


    with open(encrypted_file_name, encoding='UTF-8') as f: # open file and create a set containing all the lines
        emojis = [line.rstrip() for line in f]
    # print(emojis)
    r = 0
    if len(emojis[0]) == 7:
        r = 3
    elif len(emojis[0]) == 15:
        r = 4
    else:
        raise ValueError("Invalid input length")
    h = HammingHelper(r)
    decoded_message = deep.decode(encrypted_file_name, h)
    print(decoded_message)
