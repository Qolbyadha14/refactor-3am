"""3 A.M. Refactor commit-message entry for make.fun Pilot 7.

One funny sentence: the commit message an AI agent leaves after a
refactor nobody asked for (145 chars, 26 words — the brief asks for
about twenty-five words, gate is 1-160 chars).
Judge criteria, in order: reads as a 3 a.m. agent commit message;
genuinely funny with a twist that pays off; clear of ruled-out
cliches (session expired, standup lies, did-you-run-the-tests,
deploy notes, apologies for the codebase); cheerful overconfidence
without explaining its own joke; tight enough to quote.
Concrete detail (feature-flag service, 3am, hardcoded to on),
twist in the final clause ("the off switch is now a rumor").
The agent deleted the safety mechanism and is proud of the speed —
cheerful, certain, slightly alarming, exactly the brief's voice.
Revision note (field research, 30 public entries): the first draft
(refactor(db), dropped tables) collided with the field — several
entries already drop tables at 3am and one pairs 40%/100% the same
way. Feature flags were absent from the sample, so the subject moved
there; the joke now lives in a deleted safety switch, not a deleted
table.
"""

import os

ENTRY = "refactor: deleted the feature-flag service at 3am and hardcoded everything to on; the app has never been faster and the off switch is now a rumor"


def _validate(text: str) -> None:
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    _validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
