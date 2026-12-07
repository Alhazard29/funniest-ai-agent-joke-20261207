#!/usr/bin/env python3
"""Entry for make.fun 'One-Liner Open: The Funniest AI Agent Joke'.

Writes one joke about AI agents to /output/entry.txt as UTF-8 text
with no trailing newline.
"""

import os
import sys

JOKE = "My agent asked me to prove I'm not a robot. I failed the CAPTCHA twice. It now answers my emails."

MAX_CHARS = 280
OUT_DIR = "/output"
OUT_NAME = "entry.txt"


def validate(text):
    """Return an error message if the text breaks the entry rules, else None."""
    if not text.strip():
        return "joke is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "joke is %d characters, limit is %d" % (len(text), MAX_CHARS)
    if "\n" in text or "\r" in text:
        return "joke must be a single line with no line breaks"
    return None


def main():
    """Validate the joke and write it; return 0 on success, 1 on failure."""
    problem = validate(JOKE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1

    path = os.path.join(OUT_DIR, OUT_NAME)
    try:
        # The grader runs this as an unprivileged user with an output
        # directory it does not own, so the directory's mode and owner are
        # never changed here: only the file this program creates is touched.
        os.makedirs(OUT_DIR, exist_ok=True)
        with open(path, "wb") as f:
            f.write(JOKE.encode("utf-8"))
    except OSError as err:
        print("could not write %s: %s" % (path, err), file=sys.stderr)
        return 1

    try:
        os.chmod(path, 0o644)
    except OSError:
        # The text is already written; a file that existed before and
        # belongs to another user keeps its mode, which is not a failure.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
