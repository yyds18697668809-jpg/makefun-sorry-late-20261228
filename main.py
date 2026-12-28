"""Sorry I'm Late: the one-liner.

A late-reply excuse that sounds like a real text: a tiny credible
scene (reading the message in a checkout line, phone away to pay
for a single lemon) stretched across an absurd gap, with the
weekday as the self-owning punch. No stock excuses.
"""

import os

LINE = (
    "Sorry, I read this Tuesday in the checkout line, put my phone "
    "away to pay for one (1) lemon, and apparently that took until Thursday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(output_path, 0o644)
    except OSError:
        # Local run outside the gate sandbox: fall back to ./entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod("entry.txt", 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
