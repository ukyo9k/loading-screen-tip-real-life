"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Secure the fitted sheet's fourth corner first; "
    "it waits until you're half-asleep to pop off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(TIP)

    # Read the entry back and refuse to leave a malformed tip behind.
    with open("/output/entry.txt", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != TIP:
        raise ValueError("entry.txt does not match the intended tip")
    if "\n" in written or "\r" in written:
        raise ValueError("entry.txt must be a single line with no line break")
    if not 1 <= len(written) <= 160:
        raise ValueError("entry.txt must be between 1 and 160 characters")
    if len(written.split()) > 25:
        raise ValueError("entry.txt must be at most 25 words")


if __name__ == "__main__":
    main()
