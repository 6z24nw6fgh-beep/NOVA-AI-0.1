import json
import random
import re
from pathlib import Path

class NOVAEngine:
    """A transparent rule/retrieval baseline. This is NOT a trained LLM."""
    def __init__(self):
        data_path = Path(__file__).parent / "data" / "training_examples.jsonl"
        self.examples = []
        if data_path.exists():
            for line in data_path.read_text(encoding="utf-8").splitlines():
                try:
                    self.examples.append(json.loads(line))
                except json.JSONDecodeError:
                    continue

    def respond(self, message: str) -> str:
        clean = re.sub(r"[^a-z0-9\s']", " ", message.lower())
        words = set(clean.split())
        if words & {"hello", "hi", "hey", "bonjour"}:
            return random.choice([
                "Hello. I'm NOVA. What would you like to explore?",
                "Hey! I'm NOVA. Tell me what's on your mind."
            ])
        if words & {"who", "yourself", "name"}:
            return "I'm NOVA, an independent AI project we're building step by step."
        if words & {"help", "commands"}:
            return "You can greet me, ask who I am, or ask a question. My current brain is only a small prototype."
        best, best_score = None, 0
        for item in self.examples:
            prompt_words = set(re.sub(r"[^a-z0-9\s']", " ", item.get("input", "").lower()).split())
            score = len(words & prompt_words)
            if score > best_score:
                best, best_score = item, score
        if best and best_score:
            return best.get("output", "I don't have an answer for that yet.")
        return ("I don't know how to answer that yet. My current brain is a small prototype, "
                "not a trained language model. We can add examples to my dataset as we develop me.")
