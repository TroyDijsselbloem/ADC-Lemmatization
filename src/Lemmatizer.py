import nltk
from nltk.stem import WordNetLemmatizer


class Lemmatizer:
    """
    Class containing general methods for lemmatization.
    """
    def __init__(self):
        # instantiates a lemmatizer from WordNet
        self._lemmatizer = WordNetLemmatizer()
        # instantiates a tokenizer from nltk
        self._tokenizer = nltk.RegexpTokenizer(r'\w+')

    def _tokenize(self, document: str) -> list:
        """
        Protected method to tokenize a document.
        :param document: str
        :return: list of tokens
        """
        return self._tokenizer.tokenize(document)

    def lemmatize_word(self, word: str, pos=None) -> str:
        """
        Method to lemmatize one word.
        :param word: str
        :param pos: default=None, str (n, v, a, r, s)
        :return: str
        """
        return self._lemmatizer.lemmatize(word, pos) if pos is not None else self._lemmatizer.lemmatize(word)

    def lemmatize_sentence(self, sentence: str, pos=None) -> str:
        """
        Method to lemmatize a sentence.
        :param sentence: str
        :param pos: default=None, str (n, v, a, r, s)
        :return: str
        """
        result = []
        # iterates over all words in the sentence
        for word in self._tokenize(sentence):
            # lemmatizes depending on pos
            if pos is not None:
                result.append(self.lemmatize_word(word, pos))
            else:
                result.append(self.lemmatize_word(word))
        # returns the words joined into one string
        return ' '.join(result)

    def lemmatize_document(self, document: str) -> str:
        """
        Method to lemmatize an entire document. A document being one big string containing /n.
        :param document: str
        :return: str
        """
        result = []
        # splits the document into separate sentences and lemmatizes those
        for line in document.split('\n'):
            result.append(self.lemmatize_sentence(line))
        # recombines and return the document
        return '\n'.join(result)
