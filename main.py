"""Entry for make.fun bounty "The Solana One-Liner Open".

One line pitching Solana to someone who has never used the network: it
moves money across the world for less than a penny, and the punch lands
on the last words — the transfer finishes before the reader finishes
reading the sentence itself, so the claim proves itself while read.
Proxy judge top-1 of 5 drafts (see DRAFTS.md): beat B, C, D and E in
both orders; the self-referential twist beats the two-image drafts.
"""

from pathlib import Path

# The pitch: Solana named up front, a real network feat (worldwide
# transfer, sub-penny cost, near-instant), twist in the final words.
# Keep it one sentence: a second clause would split the punch.
TEXT = "Solana moves your money across the world for less than a penny, before you finish reading this sentence."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    # One-line bounty: the pitch must stay a single line, so any newline
    # (e.g. from an accidental edit) is rejected here, not at the judge.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # No leading/trailing whitespace: stray spaces would pad the char count.
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    return size


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    # The pitch must commit to Solana from the first word — the judge's
    # top criterion is on-subject. Lock that in so a careless edit can't
    # lose it, and keep the network (not a coin or a price) as the subject.
    assert TEXT.startswith("Solana"), "entry must name Solana up front"
    check_len(TEXT)
    # Round-trip assert below verifies the file on disk matches TEXT exactly.
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
