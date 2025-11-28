import nltk


class Tokenizer:
    """
    Class that can be used to tokenize a document.
    """
    def __init__(self):
        self._tokenizer = nltk.RegexpTokenizer(r'\w+')

    def tokenize(self, document: str) -> list:
        """
        Method that tokenises a document and returns it.
        :param document: str
        :return: list
        """
        return self._tokenizer.tokenize(document)
