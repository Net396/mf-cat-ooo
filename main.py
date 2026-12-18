"""Entry: the cat's out-of-office auto-reply.

One short line, written to entry.txt in the output
directory. Proper office language, unmistakably a cat:
asleep on the laptop, counter discipline on return.
"""
import os

# Revised: the knocked-off-counter clause is the cat signature.
# Second pass: 'warm laptop' stays, every cat owner nods.
TEXT = (
    "Out of office until further notice: I am asleep on the "
    "warm laptop, and all urgent matters will be knocked off "
    "the counter upon my return."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 280, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
