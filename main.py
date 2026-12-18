#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun entry (rebuild run232).

Writes one short line to /output/entry.txt: the out-of-office email
auto-reply a cat sets up while its owner is on vacation.

Rebuild hypothesis (round 1 finished 614/4578, 13.4%): the old line
spread its punch over three sentences and a setup note. This line uses
two beats and one specific feline grievance — a single closed door —
protested in deadpan legal/HR register, with the payoff on the last
word. See VARIANTS.md for the 28 candidates and the scoring rubric.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not
only white space, on a single line. The asserts below enforce exactly
that before anything is written, and the write itself is atomic
(temp file in the same directory, then os.replace) so a grader never
reads a half-written entry.
"""

import os
import sys
import tempfile

ENTRY = (
    "My owner's on vacation. They left one door closed, "
    "so all email is suspended until justice is served."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Assert the competition gate: 1-200 chars, one line, not blank."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1..200"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # Must round-trip as UTF-8 exactly as written.
    assert text.encode("utf-8").decode("utf-8") == text


def write_atomically(path: str, text: str) -> None:
    """Write text to path atomically via a temp file in the same dir."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main(argv: list[str]) -> int:
    # Optional explicit output path, used only for local testing when
    # /output is not writable; the grader runs with no arguments.
    output_path = argv[1] if len(argv) > 1 else OUTPUT_PATH
    check_gate(ENTRY)
    write_atomically(output_path, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
