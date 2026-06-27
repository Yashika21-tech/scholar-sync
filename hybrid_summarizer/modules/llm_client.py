import requests
import re

OLLAMA_URL = "http://localhost:11434/api/generate"


def clean_output(text):

    if not text:
        return ""

    # REMOVE BAD STARTS

    bad_starts = [
        "Sure!",
        "Sure",
        "Here’s",
        "Here's",
        "Based on",
        "OUTPUT:",
        "Answer:",
    ]

    for b in bad_starts:

        if text.startswith(b):

            parts = text.split(".", 1)

            if len(parts) > 1:
                text = parts[1]

    # REMOVE CHAT CONTINUATIONS

    stop_words = [
        "Assistant:",
        "User:",
        "Exercise",
        "Solution:",
        "Scenario:",
        "Hypothetical",
        "Q:",
        "A:",
        "Consider",
        "Imagine",
    ]

    for stop in stop_words:

        if stop in text:
            text = text.split(stop)[0]

    # REMOVE NUMBERING

    text = re.sub(r"\d+\)", "", text)
    text = re.sub(r"\d+\.", "", text)

    # CLEAN SPACES

    text = re.sub(r"\s+", " ", text).strip()

    # KEEP COMPLETE SENTENCES ONLY

    sentences = re.split(
        r'(?<=[.!?])\s+',
        text
    )

    complete = []

    for s in sentences:

        s = s.strip()

        if (
            len(s) > 15
            and s[-1] in ".!?"
        ):

            complete.append(s)

    text = " ".join(
        complete[:3]
    )

    return text.strip()


def call_llm(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi",

            "prompt": prompt,

            "stream": False,

            "options": {
                "temperature": 0.1,
                "top_p": 0.75,
                "repeat_penalty": 1.25,
                "num_predict": 120,
                "num_ctx": 1024,
            }
        },
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    raw = data.get(
        "response",
        ""
    )

    return clean_output(raw)
