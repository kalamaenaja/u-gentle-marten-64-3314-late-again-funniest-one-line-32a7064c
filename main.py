"""One-line excuse assembled from a fragment table.

Instead of one long literal, the entry is stored as a short table
where every row carries its own trailing separator. Assembly is a
single left-to-right pass that concatenates text plus separator, so
the order of the rows is the order of the sentence and nothing can
be reordered by accident. Before anything leaves the program, a
separate gate checks the assembled string: it must be non-empty,
fit the competition's character window, start with an apology and
end with a full stop, and contain no line breaks. Only a string
that passes every check is printed and written to the output file,
which keeps a malformed fragment from ever reaching the scorer.
"""

from pathlib import Path

# Each row is (fragment, separator that follows it). The last row
# carries an empty separator because the sentence ends there.
FRAGMENTS = [
    ("Sorry I'm late", " - "),
    ("I got stuck behind a hearse for forty minutes", ", and "),
    ("it felt rude to overtake a man on his last journey.", ""),
]

DESTINATION = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 159


class ExcuseAssembler:
    """Turns the fragment table into one checked entry line."""

    def __init__(self, fragments):
        self.fragments = fragments

    def build(self):
        """Concatenate every fragment with its trailing separator."""
        return "".join(text + sep for text, sep in self.fragments)

    def problems(self, text):
        """Return a list of reasons the text must not be emitted."""
        found = []
        if not text:
            found.append("empty text")
        if not MIN_CHARS <= len(text) <= MAX_CHARS:
            found.append("length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
        if not text.startswith("Sorry"):
            found.append("does not open with an apology")
        if not text.endswith("."):
            found.append("does not end with a full stop")
        if "\n" in text or "\r" in text:
            found.append("contains a line break")
        if any(not piece for piece, _ in self.fragments):
            found.append("a fragment is empty")
        return found


def deliver(text):
    """Print the entry and write it to the scorer's output file."""
    print(text)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8")


def run():
    assembler = ExcuseAssembler(FRAGMENTS)
    text = assembler.build()
    issues = assembler.problems(text)
    if issues:
        raise SystemExit("entry rejected: " + "; ".join(issues))
    deliver(text)


if __name__ == "__main__":
    run()
