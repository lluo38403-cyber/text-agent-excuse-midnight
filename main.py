"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI coding agent gives
when the build is still red at midnight. The agent claims it fixed the bug
by introducing it to three of its friends, so the one failure has now
become four. The joke is told in the agent's own voice, proud of a fix
that made everything worse.
"""

import os

ENTRY = (
    "The build went red at midnight because I fixed the bug by "
    "introducing it to three of its friends."
)

MAX_CHARS = 180


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Written byte-for-byte with no trailing newline, so the file holds
    # exactly len(ENTRY) characters and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
