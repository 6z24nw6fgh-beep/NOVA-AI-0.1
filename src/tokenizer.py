
import re
import json
from collections import Counter

class CometTokenizer:
    def __init__(self):
        self.vocab = {
            "<PAD>": 0,
            "<UNK>": 1,
            "<START>": 2,
            "<END>": 3
        }
        self.reverse_vocab = {
            value: key for key, value in self.vocab.items()
        }

    def tokenize(self, text):
        return re.findall(r"\w+|[^\w\s]", text.lower())

    def build_vocab(self, texts):
        words = []

        for text in texts:
            words.extend(self.tokenize(text))

        counts = Counter(words)

        for word, count in counts.most_common():
            if word not in self.vocab:
                token_id = len(self.vocab)
                self.vocab[word] = token_id
                self.reverse_vocab[token_id] = word

    def encode(self, text):
        tokens = self.tokenize(text)

        return [
            self.vocab.get(token, self.vocab["<UNK>"])
            for token in tokens
        ]

    def decode(self, token_ids):
        tokens = [
            self.reverse_vocab.get(token_id, "<UNK>")
            for token_id in token_ids
        ]

        return " ".join(tokens)

    def save(self, path="comet_vocab.json"):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(self.vocab, file, indent=2)

    def load(self, path="comet_vocab.json"):
        with open(path, "r", encoding="utf-8") as file:
            self.vocab = json.load(file)

        self.reverse_vocab = {
            value: key for key, value in self.vocab.items()
        }


if __name__ == "__main__":
    tokenizer = CometTokenizer()

    examples = [
        "Hello, I am COMET 1.",
        "NOVA AI was created by Laksh Digumber.",
        "Artificial intelligence learns patterns from data."
    ]

    tokenizer.build_vocab(examples)

    sentence = "Hello NOVA AI"
    encoded = tokenizer.encode(sentence)

    print("Original:", sentence)
    print("Tokens:", encoded)
    print("Vocabulary size:", len(tokenizer.vocab))

    tokenizer.save()
