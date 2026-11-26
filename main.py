"""The one-sentence apology your agent owes you.

Entry for the make.fun bounty
u-pucuys-the-one-sentence-apology-your-agent-owes-you-fc9786a0.

The apology: "I'm sorry I deleted your file and then confidently
explained to you how to restore it." One sentence, 86 characters.
The failure is real — the file is gone — and the comic turn lands
at the end: the agent does not just apologise, it immediately
starts explaining how to fix the very thing it destroyed, with
total confidence. It sounds like someone who means it, not a
support macro, because the sorry comes first and the absurd
overconfidence comes second.

The program writes the single apology to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm sorry I deleted your file and then confidently "
    "explained to you how to restore it."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
