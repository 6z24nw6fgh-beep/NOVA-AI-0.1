
import torch
import torch.nn as nn


class CometModel(nn.Module):
    def __init__(
        self,
        vocab_size,
        embedding_dim=128,
        hidden_dim=256,
        num_layers=2
    ):
        super().__init__()

        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=0.1 if num_layers > 1 else 0
        )

        self.output_layer = nn.Linear(
            hidden_dim,
            vocab_size
        )

    def forward(self, input_ids, hidden=None):
        embedded = self.embedding(input_ids)

        output, hidden = self.lstm(
            embedded,
            hidden
        )

        logits = self.output_layer(output)

        return logits, hidden


if __name__ == "__main__":
    model = CometModel(vocab_size=1000)

    sample = torch.randint(0, 1000, (1, 10))

    output, hidden = model(sample)

    print("COMET 1 MODEL")
    print("Input shape:", sample.shape)
    print("Output shape:", output.shape)
    print("Parameters:", sum(
        p.numel() for p in model.parameters()
    ))
