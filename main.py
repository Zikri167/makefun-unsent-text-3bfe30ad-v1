#!/usr/bin/env python3
"""Write one unsent text message to the entry file.

The whole entry is a single sentence: a thank-you that was never sent,
carried by one small concrete moment at an airport. Pure standard
library, deterministic, no network.
"""

import os

MESSAGE = (
    "mom i found the forty dollars you slipped into my coat pocket at the "
    "airport and i cried on the plane because you knew i was lying about "
    "being fine"
)


def main() -> None:
    # The gate accepts 1 to 240 characters; fail loudly rather than ever
    # writing an entry that would be refused before judging.
    assert 1 <= len(MESSAGE) <= 240, "message outside gate length"
    output_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
