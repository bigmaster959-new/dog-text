#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You.

Writes one original dog-to-owner text message (<=160 chars) to
/output/entry.txt, falling back to ./output/entry.txt locally.
Pure standard library. A three-minute delay, a hostage shoe, and a
very reasonable ransom: that is the whole joke, told in a dog's voice.
"""
import os

TEXT = (
    "You said home by 5. It's 5:03. Your left shoe has been moved to an "
    "undisclosed location. Dinner plus belly rubs and nobody gets chewed."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
            print(TEXT)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
