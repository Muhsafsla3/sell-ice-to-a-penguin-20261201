"""Sell Ice to a Penguin in One Line — one-line make.fun entry.

The program emits one sales pitch for glacier ice, aimed at a penguin
whose iceberg melts by noon, into /output/entry.txt.

Pure Python 3.13 standard library. No network calls, no shelling out,
no reads outside this repository, and the same bytes on every run from
any working directory.
"""

import os

TEXT = (
    "Tired of your iceberg melting by noon? "
    "This glacier ice stays frozen all summer \u2014 "
    "buy one cube today and make the whole colony jealous. "
    "Premium chill, penguin-approved."
)

FILENAME = "entry.txt"


def output_directory():
    """Where the entry file belongs: the grader's dir, else /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def target_path(directory):
    return os.path.join(directory, FILENAME)


def encode_entry():
    """The entry text as UTF-8 bytes, with no trailing newline."""
    return TEXT.encode("utf-8")


def emit(directory):
    """Create the directory if needed and write entry.txt (mode 0644)."""
    os.makedirs(directory, exist_ok=True)
    path = target_path(directory)
    with open(path, "wb") as stream:
        stream.write(encode_entry())
    os.chmod(path, 0o644)
    return path


def check(path):
    """True when the file on disk is exactly the entry bytes.

    Reads back what was written instead of trusting the write call,
    so a short or mangled write is caught before the program exits 0.
    """
    with open(path, "rb") as stream:
        return stream.read() == encode_entry()


def run():
    """Write the entry, verify it, and report the character count."""
    directory = output_directory()
    path = emit(directory)
    if not check(path):
        raise SystemExit("entry.txt does not match the entry text")
    print("wrote %s (%d characters)" % (path, len(TEXT)))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
