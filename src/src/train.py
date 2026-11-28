
import json
from pathlib import Path

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

from tokenizer import CometTokenizer
from model import CometModel


ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "training_examples.jsonl"
MODEL_DIR = ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

EPOCHS = 50
LEARNING_RATE = 0.001


def load_examples():
    examples = []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                item = json.loads(line)
                examples.append(
                    f"{item['input']} {item['output']}"
                )

    return examples


def main():
    print("COMET 1: Preparing training data...")

    texts = load_examples()

    tokenizer = CometTokenizer()
    tokenizer.build_vocab(texts)

    sequences = [
        tokenizer.encode(text)
        for text in texts
    ]

    sequences = [
        sequence for sequence in sequences
        if len(sequence) >= 2
    ]

    inputs = [sequence[:-1] for sequence in sequences]
    targets = [sequence[1:] for sequence in sequences]

    max_length = max(len(sequence) for sequence in inputs)

    padded_inputs = []
    padded_targets = []

    for x, y in zip(inputs, targets):
        padded_inputs.append(
            x + [tokenizer.pad_id] * (max_length - len(x))
        )
        padded_targets.append(
            y + [tokenizer.pad_id] * (max_length - len(y))
        )

    x_tensor = torch.tensor(padded_inputs, dtype=torch.long)
    y_tensor = torch.tensor(padded_targets, dtype=torch.long)

    dataset = TensorDataset(x_tensor, y_tensor)
    loader = DataLoader(dataset, batch_size=4, shuffle=True)

    model = CometModel(len(tokenizer.vocab))
    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=LEARNING_RATE
    )

    criterion = nn.CrossEntropyLoss(
        ignore_index=tokenizer.pad_id
    )

    print("COMET 1: Training started...")

    model.train()

    for epoch in range(EPOCHS):
        total_loss = 0

        for batch_x, batch_y in loader:
            optimizer.zero_grad()

            logits, _ = model(batch_x)

            loss = criterion(
                logits.reshape(-1, logits.size(-1)),
                batch_y.reshape(-1)
            )

            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        print(
            f"Epoch {epoch + 1}/{EPOCHS} "
            f"Loss: {total_loss / len(loader):.4f}"
        )

    torch.save(model.state_dict(), MODEL_DIR / "comet1.pt")
    tokenizer.save(MODEL_DIR / "tokenizer.json")

    print("COMET 1: Training complete!")
    print("Model saved successfully.")


if __name__ == "__main__":
    main()
