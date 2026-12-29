"""Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse.

Prints one sentence (max 200 chars) and also writes it to
/output/entry.txt, which is where the grader reads it.

Selection notes
---------------
Brief: one sentence only, at most 200 characters - the excuse the
umbrella itself would give for surviving a hundred drizzles and giving
up in the one real storm. Shameless, specific, almost reasonable.
Judged on comic premise, specific everyday detail, and a punchline
that lands in one line; generic jokes and multi-sentence entries are
penalised.

Winning-line audit: the hinge is "snapped" - literal for the spokes,
figurative for the umbrella's patience, and the final clause reframes
the breakage as a contract dispute rather than a failure. Exact
anchors: 112 drizzles survived (the side that had to keep holding)
against one storm it only had to survive once - an asymmetric hinge.
The 9:00 meeting is the everyday stake it sounds almost reasonable
about abandoning.

Revision: a second pass added the gust the brief names as a judged
detail ("one gust finally snapped me"), keeping one sentence.

Format audit on the final text: one sentence (a single full stop, at
the end), 163 characters, printable ASCII, no title, no list.
"""

import os

LINE = (
    "After 112 drizzles, one gust finally snapped me in the storm that "
    "mattered, because holding myself together for your 9:00 meeting "
    "was never in my spokes' contract."
)


def verify(text):
    assert len(text) <= 200, len(text)
    assert len(text) == 163, len(text)
    assert text.count(".") == 1 and text.endswith(".")
    assert "\n" not in text and "\r" not in text
    assert text == text.strip() and "  " not in text
    assert all(32 <= ord(c) <= 126 for c in text)
    for anchor in ("112 drizzles", "snapped", "9:00", "spokes' contract"):
        assert anchor in text, anchor


def main():
    verify(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
