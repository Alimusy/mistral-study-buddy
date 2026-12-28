"""Mistral Study Buddy: a command line study assistant that remembers the chat.

Run:  python study_buddy.py            (native Mistral SDK)
      python study_buddy.py --openai   (OpenAI compatible endpoint)
"""

import argparse
import os
import sys

from dotenv import load_dotenv

MODEL = "mistral-small-latest"
TEMPERATURE = 0.3
MAX_TOKENS = 500
SYSTEM_PROMPT = (
    "You are Study Buddy, a patient and encouraging study tutor. "
    "Explain ideas simply with short sentences and one example. "
    "Use the earlier messages to understand follow up questions. "
    "If you are not sure about something, say so."
)


def make_sender(api_key, use_openai=False):
    """Return a function that takes the message list and returns the reply text."""
    if use_openai:
        from openai import OpenAI

        client = OpenAI(api_key=api_key, base_url="https://api.mistral.ai/v1")
        create = client.chat.completions.create
    else:
        try:
            from mistralai.client import Mistral  # version 2.x
        except ImportError:
            from mistralai import Mistral  # version 1.x
        client = Mistral(api_key=api_key)
        create = client.chat.complete

    def send(messages):
        response = create(
            model=MODEL,
            messages=messages,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )
        return response.choices[0].message.content

    return send


def chat(send, read=input, write=print):
    """Run the chat loop until the student types quit or exit."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    write("Study Buddy is ready. Type quit or exit to stop.")

    while True:
        try:
            question = read("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if question.lower() in ("quit", "exit"):
            break
        if not question:
            continue

        messages.append({"role": "user", "content": question})
        try:
            answer = send(messages)
        except Exception as error:
            messages.pop()  # do not keep a question that got no answer
            write(
                "Sorry, I could not reach Mistral. Check your internet and API key, "
                f"then try again. ({type(error).__name__})"
            )
            continue

        messages.append({"role": "assistant", "content": answer})
        write(f"\nStudy Buddy: {answer}")

    write("\nGood luck with your studies!")
    return messages


def main():
    parser = argparse.ArgumentParser(description="Mistral Study Buddy")
    parser.add_argument("--openai", action="store_true", help="use the OpenAI compatible endpoint")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        sys.exit("MISTRAL_API_KEY is missing. Copy .env.example to .env and add your key.")

    chat(make_sender(api_key, args.openai))


if __name__ == "__main__":
    main()
