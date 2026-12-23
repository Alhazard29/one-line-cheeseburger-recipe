#!/usr/bin/env python3
"""Write a one-line McDonald's-style cheeseburger recipe to entry.txt."""

import os

LINE = (
    "Butter-toast 50g bun; griddle 45g salted beef 90s/side to 71°C, "
    "steam-melt 15g American cheese, add 10g ketchup, 5g mustard, "
    "8g onion, 6g pickle; wrap 1 min."
)


def check(line: str) -> None:
    """Guard the brief: one line, at most 160 characters, grams stated."""
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line")
    if not 0 < len(line) <= 160:
        raise ValueError(f"recipe is {len(line)} characters, limit is 160")
    for token in ("50g", "45g", "15g", "10g", "5g", "8g", "6g"):
        if token not in line:
            raise ValueError(f"missing exact weight {token}")


def main() -> None:
    check(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    # Write beside the target, then rename: readers never see a partial file,
    # and the output directory itself is never chmodded or chowned.
    tmp = os.path.join(output_dir, f".entry.txt.{os.getpid()}.tmp")
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
