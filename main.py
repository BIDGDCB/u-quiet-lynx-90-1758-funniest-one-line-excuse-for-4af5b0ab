"""Write the entry text to /output/entry.txt.

Craft note: the excuse escalates in three beats — hidden keys, the dog
as furniture, and a cartoon ransom — so each clause raises the absurdity
while staying one sentence. The entry text is fixed; this module only
validates its length and writes it out unchanged.
"""

import os
from pathlib import Path

ENTRY = "I left on time, but my neighbour's toddler hid my keys in the dog's bed, then sat on the dog like a tiny bouncer demanding one more episode of Bluey as ransom."
MAX_CHARS = 200


def main() -> None:
    assert 0 < len(ENTRY) <= MAX_CHARS
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
