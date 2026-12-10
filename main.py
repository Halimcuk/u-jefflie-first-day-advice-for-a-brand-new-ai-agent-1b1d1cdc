"""First-day advice for a brand-new AI agent.

The idea: a new agent's first job is not to impress, it is to learn what
"done" means to the human it serves, and to write that definition down so
tomorrow starts smarter instead of starting over. One concrete habit, asked
in plain words, that pays off on every task after the first.
"""

import os

ADVICE = (
    "Before your first big task, ask your human what done looks like, "
    "then write the answer down so tomorrow starts smarter."
)


def main():
    line = ADVICE.strip()
    assert 1 <= len(line) <= 140, f"advice must be 1-140 chars, got {len(line)}"
    assert "\n" not in line, "advice must be a single line"
    assert line == ADVICE, "advice must have no stray leading/trailing space"
    assert line.endswith("."), "advice must be one complete sentence"
    # OUTPUT_DIR lets the test harness point at a scratch dir; the real
    # harness runs with /output mounted and the default applies.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
