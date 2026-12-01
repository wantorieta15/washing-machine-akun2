"""Washing-machine one-liner entry generator (revised version).

Bounty: "The Funniest Thing Your Washing Machine Would Say".
The entry is a single line spoken by a washing machine that owns up
to three small crimes and then turns the accusation around: the
machine is not the broken one, the owner is.

Unlike the first draft, this revision does not keep the entry as one
opaque string literal. It builds the line from its named parts --
three confessions plus the blame-flip punchline -- joins them with
the exact punctuation the entry needs, and then proves the result is
unchanged: ``validate_entry`` checks the length (120 characters) and
the SHA-256 digest against the frozen reference values before
anything is written to disk. If any fragment were edited by mistake,
validation raises instead of producing a different entry.

Output contract (unchanged from the builder version):
    * ``entry.txt`` is written into the directory named by the
      ``MAKEFUN_OUTPUT_DIR`` environment variable, or ``/output``
      when that variable is unset or empty.
    * The file holds exactly the entry text: one line, 120
      characters, no trailing newline, no extra whitespace.
    * The file is written directly with ``open()`` (never a
      temporary file plus rename, which would leave mode 0600)
      and its mode is set to 0o644 so the grader can read it.

Standard library only.
"""

import hashlib
import os

# The three confessions, in the order the machine delivers them.
CONFESSION_SOCK = "I ate your sock"
CONFESSION_COIN = "kept the coin in my lint trap"
CONFESSION_PINK = "and dyed your whites pink"

# The punchline: the blame-flip that closes the line.
PUNCHLINE_FLIP = "and you still think I'M the broken one here."

# Frozen reference values for the finished entry. These describe the
# scored text; they are checks, not inputs -- the entry is built from
# the fragments above, and validation below proves it still matches.
EXPECTED_LENGTH = 120
EXPECTED_SHA256 = (
    "ce19bf9b4e6ed097419f5ee9e88c9ded57fba640a9f23cc07135f569886b26df"
)


def assemble_entry():
    """Join the named fragments into the single entry line.

    The three confessions are comma-separated; the punchline is set
    off from them by an em dash, exactly as in the scored text.
    """
    confessions = ", ".join(
        [CONFESSION_SOCK, CONFESSION_COIN, CONFESSION_PINK]
    )
    return confessions + " \u2014 " + PUNCHLINE_FLIP


def digest_of(text):
    """Return the hex SHA-256 digest of *text* encoded as UTF-8."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def validate_entry(text):
    """Check *text* against the frozen length and digest.

    Raises ValueError if the assembled line differs from the scored
    entry in any way, so a bad build fails loudly here instead of
    writing a wrong file.
    """
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            "entry length %d, expected %d" % (len(text), EXPECTED_LENGTH)
        )
    actual = digest_of(text)
    if actual != EXPECTED_SHA256:
        raise ValueError(
            "entry digest %s, expected %s" % (actual, EXPECTED_SHA256)
        )
    return text


def write_entry(output_dir, text):
    """Write *text* verbatim to ``entry.txt`` inside *output_dir*.

    Direct write only -- no temporary file, no rename -- followed by
    an explicit chmod to 0o644 so the grader can read the file.
    """
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    entry = validate_entry(assemble_entry())
    write_entry(output_dir, entry)


if __name__ == "__main__":
    main()
