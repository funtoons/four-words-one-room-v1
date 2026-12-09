"""Entry for Four Words, One Room: The Line You Said Out Loud.

Writes one line (<=140 characters): one sentence of context, then the
regretted sentence quoted as speech. Deterministic, offline, stdlib only.
"""

import os

ENTRY = (
    'Forty coworkers were still watching my shared screen. '
    '"Hang on, let me find the spreadsheet where I ranked all of you."'
)


def main() -> None:
    # Gate: UTF-8 text of 1-140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and '"' in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
