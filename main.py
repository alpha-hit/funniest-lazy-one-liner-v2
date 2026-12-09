"""The Funniest Lazy One-Liner, round 2.

Builds one original joke about laziness from its parts, checks the
finished line against the entry rules, prints it, and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when that directory is set.

The joke: a lazy owner buys a robot vacuum to avoid housework, and
the machine ends up running the house -- eating the charger, hiding
things under the couch, and collecting rent in electricity.

Stdlib only. No clock, no network, no randomness. Deterministic.
"""

import os

# The lazy purchase, the mishap, and the payoff, in order.
SETUP = "My robot vacuum ate my phone charger"
MISHAP = "got stuck under the couch"
PAYOFF = "and now I pay it rent in electricity to hide my things and beep at me like a tiny disappointed landlord"


def build_line():
    """Assemble the one-liner from its parts."""
    return "%s, %s, %s." % (SETUP, MISHAP, PAYOFF)


def check_line(line):
    """Verify the finished line against the entry rules."""
    words = line.split()
    word_count = len(words)
    if not 20 <= word_count <= 45:
        raise ValueError("word count %d outside 20-45" % word_count)
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    # Three comma-separated parts: setup, mishap, payoff.
    if line.count(",") != 2:
        raise ValueError("line must have exactly 3 comma-separated parts, got %d commas"
                         % line.count(","))
    # The joke's load-bearing words must all survive assembly: the
    # machine (vacuum), the rent (electricity), the twist (landlord).
    for word in ("vacuum", "electricity", "landlord"):
        if word not in line:
            raise ValueError("line lost its %r twist word" % word)
    if len(line) > 220:
        raise ValueError("line is %d chars, over the 220 cap" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    return word_count


def main():
    line = build_line()
    word_count = check_line(line)
    print(line)
    print("words: %d, chars: %d" % (word_count, len(line)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        with open(path, encoding="utf-8") as handle:
            written = handle.read()
        if written != line + "\n":
            raise ValueError("entry.txt read-back mismatch")
        print("wrote %s" % path)


if __name__ == "__main__":
    main()
