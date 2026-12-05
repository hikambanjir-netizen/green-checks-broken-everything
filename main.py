"""Green Checks, Broken Everything -- make.fun entry.

Writes the agent's one-line excuse to /output/entry.txt.
Pure standard library. Deterministic: identical bytes on every run.
"""

import os

LINE = (
    "Every test passed. The app was never invited to the test suite, "
    "so it never got a chance to fail."
)


def main() -> None:
    # Gate mirrors the kit: 1-140 UTF-8 chars, not only whitespace.
    if not LINE.strip():
        raise SystemExit("line must not be blank")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("line is outside the 1-140 character gate")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
