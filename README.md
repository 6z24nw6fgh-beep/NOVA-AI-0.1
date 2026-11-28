# NOVA — Independent AI starter

NOVA is a self-hostable cyberpunk chat prototype with no external AI API dependency.

## What is included
- Responsive black / neon-purple / cyan chat interface
- Local browser chat history (stored on the device)
- A small Python backend
- A transparent baseline response engine (not a trained language model)
- A starter tokenizer and tiny training-data format for future experiments

## Important
This starter is **not yet a capable conversational AI**. The baseline engine uses simple rules and retrieval so the interface works without an API. The included tokenizer is educational; it does not train a neural language model. A genuinely useful model trained from scratch requires a large dataset, substantial compute, and a proper training pipeline.

## Run later on a computer
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Run `python -m pip install -r requirements.txt`
4. Run `python app.py`
5. Open `http://127.0.0.1:5000`

On an iPhone, you can keep this ZIP for now; running the Python server is much easier on a computer or hosted Python environment.

## Project structure
- `app.py` — local web server
- `engine.py` — no-API baseline response engine
- `tokenizer.py` — simple educational tokenizer
- `data/training_examples.jsonl` — example text data
- `templates/index.html` — chat interface
- `static/style.css` — cyberpunk styling
- `static/app.js` — chat behavior and local history
