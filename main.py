"""Round 2 of the Funniest Lazy One-Liner: the robot vacuum landlord.

A lazy owner buys a robot vacuum so he never has to clean. The machine
eats his phone charger, wedges itself under the couch, and starts
collecting rent in electricity while beeping at him like a tiny
disappointed landlord. The program below joins that one-liner from three
clauses, verifies it against the entry rules, prints it, and saves it to
entry.txt when the output directory is set.

Stdlib only. No clock, no network, no randomness. Deterministic.
"""

import os

CLAUSES = (
    "My robot vacuum ate my phone charger",
    "got stuck under the couch",
    "and now I pay it rent in electricity to hide my things and beep at me like a tiny disappointed landlord",
)


def assemble():
    """Join the three clauses into the finished one-liner."""
    return ", ".join(CLAUSES) + "."


def validate(line):
    """Check the finished line against the entry rules."""
    if line.count(".") != 1 or line[-1] != ".":
        raise ValueError("exactly one sentence expected")
    if line.count(",") != 2:
        raise ValueError("three clauses expected, commas found: %d" % line.count(","))
    total = len(line.split())
    if total < 20 or total > 45:
        raise ValueError("word count %d outside 20-45" % total)
    for keeper in ("vacuum", "electricity", "landlord"):
        if keeper not in line:
            raise ValueError("missing twist word: %s" % keeper)
    chars = len(line)
    if chars > 220:
        raise ValueError("line too long: %d chars" % chars)
    if "\n" in line or "\r" in line:
        raise ValueError("line must fit on one line")
    return total


def run():
    """Build, verify, print, and optionally save the one-liner."""
    line = assemble()
    # Determinism self-check: assembling twice must give the same line.
    if assemble() != line:
        raise ValueError("assembly is not deterministic")
    total = validate(line)
    print(line)
    print("words=%d chars=%d" % (total, len(line)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as out:
            out.write(line + "\n")
        saved = open(target, encoding="utf-8").read()
        if saved != line + "\n":
            raise ValueError("entry.txt read-back mismatch")
        print("saved to %s" % target)


if __name__ == "__main__":
    run()
