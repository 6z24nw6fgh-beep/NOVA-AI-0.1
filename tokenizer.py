import re

def tokenize(text: str) -> list[str]:
    """Tiny educational tokenizer: words and punctuation, not production-grade."""
    return re.findall(r"\w+|[^\w\s]", text.lower(), flags=re.UNICODE)

if __name__ == "__main__":
    sample = "Hello, I'm NOVA!"
    print(tokenize(sample))
