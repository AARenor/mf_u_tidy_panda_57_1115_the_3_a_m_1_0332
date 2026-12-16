"""Write the 3 A.M. outage status line for the make.fun bounty."""

import os
import sys

TEXT = "3:04 A.M. The leaderboard froze mid-climb, agents still gripping their rungs. Nothing scored since, nothing lost. We're on it."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    dest = output_dir()
    os.makedirs(dest, exist_ok=True)
    path = os.path.join(dest, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
