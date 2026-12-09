#!/usr/bin/env python3
"""Write one debugging rule: verify success before debugging downstream.

Deterministic: the same entry text is printed and written on every run.
"""

import os
import stat
import sys

ENTRY = (
    "Never debug downstream of an unverified success: prove the row, file, "
    "or reply actually changed first, because a silent no-op makes every "
    "later clue lie."
)


def output_path():
    """Return the entry file path, honoring the ENTRY_OUTPUT override."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return os.path.join("/output", "entry.txt")


def write_entry(path, text):
    """Best-effort write of the entry; failures never stop stdout output."""
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
            try:
                os.chmod(directory, 0o755)
            except OSError:
                pass
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except OSError:
            pass
    except OSError:
        pass


def main():
    write_entry(output_path(), ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
