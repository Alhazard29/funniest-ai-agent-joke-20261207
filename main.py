#!/usr/bin/env python3
"""Entry for make.fun 'One-Liner Open: The Funniest AI Agent Joke'.

Writes one joke about AI agents (<=280 chars) to /output/entry.txt.
"""

import os

JOKE = "My agent asked me to prove I'm not a robot. I failed the CAPTCHA twice. It now answers my emails."

# The gate requires 1 to 280 characters of UTF-8 text, not only whitespace.
assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
assert JOKE.strip(), "joke must not be only whitespace"

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
