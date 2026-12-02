"""Late Again: Funniest One-Line Excuse.

The joke is built in two beats inside a single sentence. The setup is
an ordinary, believable traffic complaint -- stuck behind a hearse --
and the punchline is a politeness rule stretched past all sense:
treating overtaking as rude to the dead man inside it. The humour
comes from the speaker staying deadpan and reasonable about an absurd
courtesy, which is exactly what makes it sound like a real excuse
someone would give their boss with a straight face.
"""

LINE = "Sorry I'm late - I got stuck behind a hearse for forty minutes, and it felt rude to overtake a man on his last journey."


def main():
    print(LINE)
    # The competition's scorer reads this file: one line, 1-159 chars.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
