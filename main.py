"""Write the strategic-asset call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Washington writes export laws for AI chips; Bitcoin gets no "
    "such respect."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Guarded like a weapon on one side, ignored on the other.
    law_dir = os.path.dirname(OUTPUT)
    os.makedirs(law_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
