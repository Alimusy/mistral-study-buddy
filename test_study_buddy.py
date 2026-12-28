"""Tests use a fake sender, so no API key or internet is needed."""

from study_buddy import chat


def run(inputs, send):
    lines = iter(inputs)
    output = []
    messages = chat(send, read=lambda _: next(lines), write=output.append)
    return messages, output


def test_keeps_history_across_turns():
    seen = []

    def send(messages):
        seen.append(len(messages))
        return "ok"

    messages, _ = run(["one", "two", "three", "quit"], send)
    assert seen == [2, 4, 6]
    assert [m["role"] for m in messages] == ["system"] + ["user", "assistant"] * 3


def test_api_error_does_not_crash():
    def send(messages):
        raise ConnectionError("offline")

    messages, output = run(["hello", "exit"], send)
    assert len(messages) == 1
    assert any("could not reach Mistral" in line for line in output)
