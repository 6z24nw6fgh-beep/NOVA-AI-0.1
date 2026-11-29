
import json
import random
import re
from pathlib import Path


class NOVAEngine:
    def __init__(self):
        self.name = "NOVA"
        self.owner = "Laksh Digumber"
        self.memory = {}

        data_path = Path(__file__).parent / "data" / "training_examples.jsonl"
        self.examples = []

        if data_path.exists():
            for line in data_path.read_text(encoding="utf-8").splitlines():
                try:
                    self.examples.append(json.loads(line))
                except json.JSONDecodeError:
                    continue

    def respond(self, message: str) -> str:
        text = message.strip()
        clean = re.sub(r"[^a-z0-9\s']", " ", text.lower())
        words = set(clean.split())

        if not text:
            return "I'm listening. Send me a message."

        # Identity
        if any(x in clean for x in [
            "who are you", "your name", "what is your name"
        ]):
            return "I'm NOVA, an independent AI project created to grow through development and training."

        # Creator
        if any(x in clean for x in [
            "who created you", "who made you",
            "who is your owner", "who owns you",
            "who developed you", "your creator"
        ]):
            return "My creator and owner is Laksh Digumber."

        # Greetings
        if words & {"hello", "hi", "hey", "bonjour"}:
            return random.choice([
                "Hello! I'm NOVA. What shall we explore today?",
                "Hey! Good to hear from you.",
                "Hello! I'm ready to learn and chat."
            ])

        # Memory
        remember = re.match(
            r"(?:remember that|my name is|i am)\s+(.+)",
            text,
            re.IGNORECASE
        )

        if remember:
            information = remember.group(1).strip()
            self.memory["user_information"] = information
            return "I'll remember that during this session: " + information

        if "what do you remember" in clean:
            return self.memory.get(
                "user_information",
                "I haven't learned anything about you yet."
            )

        # Help
        if words & {"help", "commands"}:
            return (
                "I'm NOVA COMET 1.\n"
                "You can talk to me, ask about my identity, "
                "or teach me using examples."
            )

        # Training example retrieval
        best = None
        best_score = 0

        for item in self.examples:
            prompt = item.get("input", "").lower()
            prompt_words = set(
                re.sub(r"[^a-z0-9\s']", " ", prompt).split()
            )

            if not prompt_words:
                continue

            score = len(words & prompt_words) / len(words | prompt_words)

            if score > best_score:
                best = item
                best_score = score

        if best and best_score >= 0.2:
            return best.get("output", "I don't know that yet.")

        return (
            "That's an interesting question. "
            "I don't have enough knowledge to answer accurately yet. "
            "My knowledge will grow as we improve my training system."
        )
