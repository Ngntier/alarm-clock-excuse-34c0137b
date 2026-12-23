"""Write one line: an alarm clock's excuse for not waking its owner."""

import os

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
MAX_LINE_LENGTH = 160

# The clock has learned, from years of being slapped into snooze,
# that silence is the only alarm its owner has never argued with.
EXCUSE = (
    "Every time I do my job, you slap me and beg for five more "
    "minutes — so today I skipped the violence and let us both sleep in."
)


def validated_excuse():
    """Return the excuse, guaranteeing it fits the one-line limits."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= MAX_LINE_LENGTH:
        raise ValueError(f"excuse must be 1-{MAX_LINE_LENGTH} characters")
    return line


def resolve_output_dir():
    """Return the directory the entry file belongs in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(line, output_dir):
    """Write ``line`` as UTF-8 text to entry.txt inside ``output_dir``."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line)
    return entry_path


def main():
    """Emit the alarm clock's excuse to the configured output directory."""
    write_entry(validated_excuse(), resolve_output_dir())


if __name__ == "__main__":
    main()
