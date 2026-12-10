# SPDX-License-Identifier: MIT
import os

TEXT = "Wonton, left ear torn and tail kinked an inch from the tip, drags my warm left sock to the radiator's clicking corner at 3:17 a.m., settles on it like buried treasure, and leaves me the evidence."


def main():
    # Gate: /output/entry.txt, UTF-8, 1..200 chars, one line, non-blank (strict prose cap: 195 chars).
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
