import math

class HammingHelper:
    def __init__(self, num_redundancy_bits:int):
        self.r = num_redundancy_bits
        self.n = (2 ** self.r) - 1  # Total bits in codeword
        self.k = self.n - self.r    # Data bits in codeword

    def parity(self, data:str):
        """
        Calculate the parity bit for the given data.

        Args:
            data (str): A binary string representing the data.

        Returns:
            int: The parity bit (0 or 1).

        Examples:
            >>> HammingHelper(3).parity('1011')
            1
            >>> HammingHelper(3).parity('1001')
            0
        """
        sum = 0
        for i in data:
            sum+=int(i)
        return sum%2

    def pad_message(self, data):
        # pads the binary messages by adding a '-' symbol where there should be a parity bit
        num_parity = math.floor(math.log2(len(data)))
        total_length = num_parity + len(data)
        temp_parity = 0
        count = 0
        codeword = ""
        for i in range(1, total_length+2):
            if i == 2**temp_parity:
                codeword = codeword + "-"
                temp_parity+=1
            else:
                codeword = codeword + data[count]
                count+=1
        return codeword

    def get_parity_bit(self, codeword, position): # position is position of the parity bit
        # returns the correct value for a parity bit
        i = position
        count_string = ""
        while i < len(codeword) + 1: # loop through entire binary message
            temp = codeword[i-1:i+position-1]
            count_string = count_string + temp
            i+=(2*position)
        # print("count_string: " + count_string)
        # print(self.parity(count_string[1:]))
        return self.parity(count_string[1:])

    def to_codeword(self, data: str) -> str:
        """
        Convert data to a Hamming codeword.

        Args:
            data (str): A binary string representing the data.

        Returns:
            str: The Hamming codeword.

        Raises:
            ValueError: If the codeword length does not match the expected length.

        Examples:
            >>> h = HammingHelper(3)
            >>> h.to_codeword('1010')
            '1011010'
            >>> h.to_codeword('1111')
            '1111111'
        """
        if len(data) != 4 and len(data) != 11:
            raise ValueError("Invalid input length")
        padded = self.pad_message(data)
        # print(padded)
        i = 1
        while i < len(padded)+1: # loop through entire binary message
            if math.log2(i).is_integer(): # if the position contains a parity bit
                bit_value = self.get_parity_bit(padded, i)
                padded = padded.replace('-', str(bit_value), 1)
            i+=1
        return padded

    def is_valid(self, codeword: str) -> bool:
        """
        Check if a given codeword is valid.

        Args:
            codeword (str): A binary string representing the codeword.

        Returns:
            bool: True if the codeword is valid, False otherwise.

        Examples:
            >>> h = HammingHelper(3)
            >>> h.is_valid('1010101')
            True
            >>> h.is_valid('1010100')
            False
        """
        if len(codeword) != 7 and len(codeword) != 15:
            return False
        message = self.extract_data(codeword)
        correct = self.to_codeword(message)
        # print(message)
        # print("test: " + codeword)
        # print("correct: " + correct)
        if correct == codeword:
            return True
        else:
            return False

    def compare(self, word1, word2):
        # compares two strings and returns a set of the indexes that do not match
        incorrect_index = []
        for i in range(len(word1)):
            if not word1[i] == word2[i]:
                incorrect_index.append(i+1)
        # print("i: " + str(incorrect_index))
        return incorrect_index

    def to_binary(self, n:int) -> str:
        # Converts an integer to a binary
        return str(bin(n))[2:]

    def bin_to_dec(self, n: str) -> int:
        sum = 0
        count = 0
        for i in range(len(n) - 1, -1, -1):
            if n[i] == '1':
                sum+=2**count
            count+=1
        return sum

    def syndrome(self, codeword: str) -> str:
        """
        Calculate the syndrome for a given codeword.

        Args:
            codeword (str): A binary string representing the codeword.

        Returns:
            str: The syndrome as a binary string.

        Raises:
            ValueError: If the codeword length does not match the expected length.

        Examples:
            >>> h = HammingHelper(3)
            >>> h.syndrome('1011010')
            '000'
            >>> h.syndrome('1010100')
            '111'
        """
        if len(codeword) != 7 and len(codeword) != 15:
            raise ValueError("Invalid input length")
        message = self.extract_data(codeword)
        correct = self.to_codeword(message)
        if self.is_valid(codeword): # returns '000' or '0000' if there is no error
            if len(codeword) == 7:
                return '000'
            else:
                return '0000'
        else:
             wrong_index = self.compare(correct, codeword)
             if len(codeword) == 7:
                 return self.to_binary(sum(wrong_index)).zfill(3)
             else:
                 return self.to_binary(sum(wrong_index)).zfill(4)

    def correct(self, codeword: str) -> str:
        """
        Correct a single-bit error in the codeword, if present. If no error is present,
        returns the original codeword

        Args:
            codeword (str): A binary string representing the codeword.

        Returns:
            bool: True if the codeword was corrected, False otherwise.

        Raises:
            ValueError: If the codeword length does not match the expected length.

        Examples:
            >>> h = HammingHelper(3)
            >>> h.correct('1011011')
            '1011010'
            >>> h.correct('1010101')
            '1010101'
        """
        # message = self.extract_data(codeword)
        # correct = self.to_codeword(message)
        # print(correct)
        # print(codeword)
        if len(codeword) != 7 and len(codeword) != 15:
            raise ValueError("Invalid input length")
        if self.is_valid(codeword):
            return codeword
        else:
            wrong_index = self.bin_to_dec(self.syndrome(codeword)) # gets the index of the syndrome in the message
            # print("wrong_index: " + str(wrong_index))
            # changes the value of the syndrome to the opposite value
            if codeword[wrong_index - 1] == '0':
                codeword = codeword[:wrong_index-1] + '1' + codeword[wrong_index:]
            else:
                codeword = codeword[:wrong_index-1] + '0' + codeword[wrong_index:]
            return codeword

    def extract_data(self, codeword: str) -> str:
        """
        Extract data from a Hamming codeword independent of whether an error exists.

        Args:
            codeword (str): A binary string representing the codeword.

        Returns:
            str: The extracted data.

        Raises:
            ValueError: If the codeword length does not match the expected length.

        Examples:
            >>> h = HammingHelper(3)
            >>> h.extract_data('1010101')
            '1101'
            >>> h.extract_data('1110111')
            '1111'
        """
        if len(codeword) != 7 and len(codeword) != 15:
            raise ValueError("Invalid input length")
        for i in range(math.ceil(math.log2(len(codeword)))): # loops through the codeword and replaces each parity bit with a dash
            codeword = codeword[:2**i-1]+"-"+codeword[2**i:]
        return codeword.replace("-","") # removes all dashes, leaving the original message

    def __str__(self) -> str:
        """
        Return a string representation of the HammingHelper instance.

        Returns:
            str: A string describing the HammingHelper instance.

        Examples:
            >>> h = HammingHelper(3)
            >>> str(h)
            'HammingHelper(r=3, n=7, k=4)'
        """
        return f"HammingHelper(r={self.r}, n={self.n}, k={self.k})"

if __name__ == '__main__':
    r=3
    data = "1011"
    data2 = "1001"
    valid_codeword = "1011010"
    invalid_codeword = "1011011"
    hamming = HammingHelper(3)
    print(hamming)

    codeword_data = hamming.to_codeword(data)
    codeword_data2 = hamming.to_codeword(data2)
    print(f"Hamming Codeword for {data}: ", codeword_data)
    print(f"Bit Parity of {repr(data)}: ", hamming.parity(data))

    print(f"Is {repr(valid_codeword)} a valid codeword? ", hamming.is_valid(valid_codeword))
    print(f"Syndrome of {repr(valid_codeword)}: ", hamming.syndrome(valid_codeword))
    print(f"Is {repr(invalid_codeword)} a valid codeword? ", hamming.is_valid(invalid_codeword))
    print(f"Syndrome of {repr(invalid_codeword)}: ", hamming.syndrome(invalid_codeword))

    corrected = hamming.correct(invalid_codeword)
    print(f"Corrected {repr(invalid_codeword)}: ", corrected)

    print(f"Extracted data from {repr(codeword_data)}: ", hamming.extract_data(codeword_data))
    print(f"Extracted data from {repr(codeword_data2)}: ", hamming.extract_data(codeword_data2))
