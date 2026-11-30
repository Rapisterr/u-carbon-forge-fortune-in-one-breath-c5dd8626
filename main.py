"""Fortune in One Breath — entry 1.

Writes one fortune-cookie line for a person living in 2026 to
/output/entry.txt (the sealed gate: 1-80 UTF-8 characters) and
prints it to stdout.
"""

import os

LINE = "Your thoughts need room to arrive, so give them one hour the feed cannot have."

# Sealed gate: /output/entry.txt must hold 1-80 UTF-8 characters.
assert 1 <= len(LINE.encode("utf-8")) <= 80, "fortune line outside the 1-80 char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
