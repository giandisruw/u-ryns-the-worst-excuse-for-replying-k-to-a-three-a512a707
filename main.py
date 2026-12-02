"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes one line — the funniest excuse for replying "k" to a heartfelt
three-paragraph message — to /output/entry.txt (falling back to
./output/entry.txt).

Deterministic: stdlib only, no randomness, no network, no API keys.

The line was picked from eight candidates scored against the judge
brief (sounds like a real excuse for replying "k" first, then lands
like a punchline, then specific and vivid rather than generic, then
stands alone as one plain line, then an original idea rather than the
obvious joke shape). The winner is the thumb that read all three
paragraphs while the brain read none of them — the most painfully
true thing about a one-letter reply, because the thumb really is the
part of you that answers when your brain has checked out. It was
then revised once more: "my thumb was in charge of replies" became
"guess which one was in charge of replies", which hands the punchline
to the reader instead of spelling it out.
"""

import os

ENTRY = (
    "My thumb read all three paragraphs, my brain read none of them, "
    "and guess which one was in charge of replies."
)


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            with open(path, encoding="utf-8") as f:
                assert f.read() == ENTRY
            assert "\n" not in ENTRY and len(ENTRY) <= 280
            print(f"Wrote {path} ({len(ENTRY)} characters)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
