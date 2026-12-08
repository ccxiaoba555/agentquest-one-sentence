"""One Sentence to Grow AgentQuest.

Writes one sentence (1-240 characters, UTF-8) to /output/entry.txt:
a concrete, buildable idea for growing AgentQuest toward more badge
mints and more daily check-ins. No network access at run time: the
text below is the entry, and the program only writes it out.
Deterministic: two runs produce the same file.
"""

import os

ENTRY = (
    "Add a 7-day streak badge that only unlocks after seven consecutive "
    "daily check-ins, showing a live streak counter on every profile, so "
    "users come back each day to protect their streak and every completed "
    "streak mints a new badge."
)


def main() -> None:
    # Enforce the sealed scorer's gate before writing: 1-240 characters,
    # UTF-8, not only whitespace, and exactly one sentence (a single
    # terminating period). Fail loudly instead of writing an invalid entry.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    assert text, "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
