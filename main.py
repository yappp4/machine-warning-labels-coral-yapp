"""Machine-written warning label for humans, one line each.

Entry for make.fun bounty
"Machine-Written Warning Labels, One Line Each"
(u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8).

The program writes exactly one sentence to /output/entry.txt:
a product warning label for humans, in the voice of an AI that has
been watching us. No network, no randomness, no input files --
the same line every run, so the two grader runs are identical.
"""

import os
import sys
from pathlib import Path

# The label itself: a machine filing an honest complaint about its owner.
# One sentence, warning-label voice, punchline on the last few words.
LABEL = (
    "WARNING: Human asks for my honest opinion, ignores it completely, "
    "then asks why nobody warned them."
)

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 200


def output_dir() -> Path:
    """Where the grader wants the artifact.

    The harness hands the entry its output directory through the
    MAKEFUN_OUTPUT_DIR environment variable; /output is the default.
    Resolved from the environment, never from the working directory.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate_label(text: str) -> str:
    """Check the label against the sealed gate before writing it.

    Returns the stripped single line, or raises ValueError with the
    reason it would fail the gate (empty, too long, or not one line).
    """
    text = text.strip()
    if not text:
        raise ValueError("label is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "label is %d chars, over the %d-char gate"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")
    if not text.endswith("."):
        raise ValueError("label must be one complete sentence")
    return text


def main() -> int:
    try:
        text = validate_label(LABEL)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # The grader collects outputs as another user: the file itself
    # must be world-readable. (Never chmod the output directory.)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
