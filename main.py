#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint.

Writes one line of comedy about Wi-Fi passwords to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it to stdout.
Deterministic: same bytes every run.
"""

import os

LINE = (
    "I am the router's password. I have been changed 1,024 times by people "
    "who then wrote me down and taped me to the very thing I protect."
)

TEXT = LINE.strip() + "\n"


def validate(text: str) -> str | None:
    """Check the line against the competition gate.

    Returns an error message naming the failing rule, or None if valid.
    Gate (kit RULES.txt): UTF-8 text, 1-140 characters, not only whitespace.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"line is not valid UTF-8: {exc}"
    body = text.strip()
    if not body:
        return "line is only whitespace"
    if len(body) < 1 or len(body) > 140:
        return f"line is {len(body)} chars, outside the 1-140 char gate"
    if "\n" in body:
        return "line is not a single line"
    return None


def main() -> int:
    error = validate(TEXT)
    if error is not None:
        print(f"invalid entry: {error}", file=__import__("sys").stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(TEXT, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
