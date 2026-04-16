class FrequentWords:
    """
    A class to track and return the top n most frequently used words.
    """
    def __init__(self, n):
        """
        Initialise the FrequentWords object.

        Args:
            n (int): Number of top frequent words to track. Default is 10.
        """
        self.n = n
        self.word_count = {}

    def process_word(self, word):
        """
        Process a signle word and update its frequency count.

        Args:
            word (str): The word to process.
        """
        word = word.lower()

        if word in self.word_count:
            self.word_count[word] += 1
        else:
            self.word_count[word] = 1
    
    def get_top_n(self):
        """
        Retrieve the top n most frequent words.

        Returns:
            list: A list of tuples (word, frequency) sorted by frequency.
        """
        items = list(self.word_count.items())

        for i in range(len(items)):
            for j in range(i + 1, len(items)):
                if items[j][1] > items[i][1]:
                    items[i],items[j] = items[j], items[i]

        return items[:self.n]

text = input("Please enter a text: ")

try:
    num = int(input("Set the number of n frequently used words: "))
except ValueError:
    num = 10

fw = FrequentWords(num)

for word in text.split():
    fw.process_word(word)

print("Top words: ", fw.get_top_n())