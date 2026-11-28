
import json
from pathlib import Path


class CometDataset:
    def __init__(self, file_path="data/training_examples.jsonl"):
        self.file_path = Path(file_path)
        self.examples = []

    def load(self):
        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Training dataset not found: {self.file_path}"
            )

        self.examples = []

        with self.file_path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue

                try:
                    example = json.loads(line)
                except json.JSONDecodeError as error:
                    raise ValueError(
                        f"Invalid JSON on line {line_number}: {error}"
                    )

                if not isinstance(example, dict):
                    raise ValueError(
                        f"Line {line_number} must contain a JSON object."
                    )

                if "input" not in example or "output" not in example:
                    raise ValueError(
                        f"Line {line_number} needs input and output."
                    )

                self.examples.append({
                    "input": str(example["input"]),
                    "output": str(example["output"])
                })

        return self.examples

    def get_inputs(self):
        return [item["input"] for item in self.examples]

    def get_outputs(self):
        return [item["output"] for item in self.examples]

    def __len__(self):
        return len(self.examples)


if __name__ == "__main__":
    dataset = CometDataset()
    examples = dataset.load()

    print("COMET 1 DATASET")
    print("----------------")
    print("Examples:", len(dataset))
    print("First input:", examples[0]["input"])
    print("First output:", examples[0]["output"])
