#!/usr/bin/env python3
"""Write one exact BTC/USD close call for tomorrow to /output/entry.txt.

The call is deliberately unhedged: an exact close level first, then the
single technical catalyst (failed $50,000 reclaim into the $45,000
options magnet through $46,000 support) that drives it there.
Stdlib only; falls back to ./entry.txt when /output is not writable
(local test runs), and the written file is chmod 0644 only.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $45,820: the failed $50,000 reclaim breaks "
    "$46,000 support and pulls price toward the $45,000 options magnet."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def validate(text):
    assert 1 <= len(text) <= 160, len(text)
    assert text.strip() == text
    assert "\n" not in text
    assert "$45,820" in text and "tomorrow" in text
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = validate(ENTRY)
    try:
        write_entry(output_path(), text)
    except OSError:
        write_entry(os.path.join(os.getcwd(), "entry.txt"), text)
    print(text)


if __name__ == "__main__":
    main()
