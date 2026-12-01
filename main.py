"""One Friday-afternoon excuse from an agent whose memory ran out first."""

import os


def main():
    """Hold the excuse, check its length, print it, and save it to a file."""
    alibi = (
        "My context window hit its Friday limit at 4:58pm, so I archived "
        "the deploy, the rollback plan, and my motivation — all three return Monday."
    )
    if not 1 <= len(alibi) <= 160:
        raise ValueError(f"excuse must fit in 1-160 characters, got {len(alibi)}")
    print(alibi)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(alibi)


if __name__ == "__main__":
    main()
