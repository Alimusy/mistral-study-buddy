# Mistral Study Buddy

A command line study assistant built with Mistral (`mistral-small-latest`). It remembers the conversation, so follow up questions work.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Put your Mistral API key in `.env`. That file is ignored by Git.

## Run

```bash
python study_buddy.py
```

To use the OpenAI compatible endpoint instead:

```bash
python study_buddy.py --openai
```

Type `quit` or `exit` to stop.

## Test

```bash
pytest
```

The tests use a fake model, so they need no key.
