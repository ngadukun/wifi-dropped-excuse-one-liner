"""Write the router's one-line excuse for dropping the connection."""

import os
from pathlib import Path


EXCUSE = (
    "I didn't drop you: 47 devices demanded 4K, your fridge renewed "
    "its DHCP lease 400 times, and my blinking light filed for "
    "workers' comp."
)


def output_directory():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent


def check_excuse(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("the excuse must fit within 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must stay on one line")
    if "#" in text or "http" in text.lower():
        raise ValueError("the excuse must not carry links or hashtags")


def main():
    check_excuse(EXCUSE)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
