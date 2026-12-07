"""Entry for 'The GPS Has No Idea Where You Are' (variant 2).

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who has just missed an exit, to /output/entry.txt. Pure stdlib,
deterministic, no network.
"""

import os

def get_line() -> str:
    """Return the single GPS joke line for this entry."""
    return (
        "You missed your exit, so I have found you a better one: turn right "
        "at the next junction and drive straight into the lake. Your "
        "destination is just on the other side, trust me."
    )


LINE = get_line()


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
