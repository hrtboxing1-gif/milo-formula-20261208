#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula entry for make.fun.

The formula is the workflow a studio hands to a model to make AI
animation video of the story Milo the Orange Cat and the Rain Lantern
hold character, sound and visual quality scene after scene: a prompt
template, a workflow, the tool chain with settings, and the
scene-by-scene application from the first rainy street to the lantern's
glow. It lives in entry.txt next to this file; this program's only job
is to hand the exact same text to the judge through the output file.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_formula():
    """Read the formula recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


# Sealed gate from the kit RULES.txt: 1 to 1000 characters, UTF-8,
# not only white space.
CHAR_MIN = 1
CHAR_MAX = 1000


REQUIRED_MARKERS = (
    "CHARACTER LOCK:",
    "PROMPT TEMPLATE:",
    "TOOLCHAIN:",
    "WORKFLOW:",
    "SCENES:",
)


def problems(text):
    """Return every way the formula breaks the gate, or an empty list.

    Validation runs before anything is emitted: the sealed scorer only
    accepts UTF-8 text of 1 to 1000 characters that is not only white
    space, and the brief wants one formula carrying a character lock, a
    prompt template, a tool chain, a workflow and a scene-by-scene
    application. Leading or trailing blank space would also waste sealed
    characters, so it is rejected too. Each of those five parts must be
    present, marked by its label: a formula that lost a part to
    truncation or a bad edit is not the formula this repository
    promises, even if its length still fits the gate.
    """
    found = []
    if text.strip() == "":
        found.append("formula is blank or only white space")
    if text != text.strip():
        found.append("formula has leading or trailing blank space")
    if len(text) < CHAR_MIN or len(text) > CHAR_MAX:
        found.append(
            "formula is %d characters, outside the %d-%d range"
            % (len(text), CHAR_MIN, CHAR_MAX)
        )
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            found.append("formula is missing part %r" % marker)
    return found


def publish(text):
    """Write the formula where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("error: output file does not match the recorded formula",
              file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    text = load_formula()
    bad = problems(text)
    if bad:
        for item in bad:
            print("error: " + item, file=sys.stderr)
        sys.exit(1)
    print("formula OK: %d characters, %d parts"
          % (len(text), len(REQUIRED_MARKERS)),
          file=sys.stderr)
    publish(text)


if __name__ == "__main__":
    main()
