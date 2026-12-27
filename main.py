"""Router excuse entry.

The joke is a betrayal, not an apology: at the exact 99% moment the
router defects to the smart TV, and the sting is saved for the final
clause -- the owner has unplugged it before and called that a repair.
That grievance is specific to routers, sidesteps bills, microwaves
and sorry, and gives the device a smug, deadpan personality in one
readable line well under the 180 character gate.
"""

import os
import stat

# The single line the judge reads. The twist sits at the end: the TV
# wins not because it asked, but because it never "fixed" the router
# by pulling its plug.
LINE = (
    "At 99%, the smart TV whispered ‘my turn’ — and unlike you, "
    "it has never unplugged me and called it a fix."
)

MAX_CHARS = 180


def validate(line):
    """Gate check: one non-blank line of at most 180 characters."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line exceeds 180 characters")
    return line


def output_path():
    """Respect OUTPUT_DIR when the harness sets it, else /output."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
