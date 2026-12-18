"""Cat's out-of-office auto-reply: one line, written to /output/entry.txt."""

import os

ENTRY = (
    "Out of office: my human is on vacation, so I'll sit on your email to "
    "keep it warm, then leave it dead on their pillow like a mouse. "
    "You're welcome."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
