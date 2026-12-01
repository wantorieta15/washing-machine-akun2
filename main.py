"""Entry generator for the Make Fun bounty "The Funniest Thing Your Washing Machine Would Say".

This module produces the submission file for the bounty: a single line
spoken in the first person by a washing machine. The joke works because
it stacks three machine-only confessions — a swallowed sock, a coin
kept in the lint trap, whites dyed pink — and then flips the blame
back on the owner: the machine is not the broken one here. The voice
stays smug and defensive from the first word to the last, and every
image in it (sock, lint trap, spin, pink whites) could only come from
a washing machine's drum, never from any other appliance.

Output contract (do not change):
    * The program writes exactly one file, ``entry.txt``, into the
      directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable
      (falling back to ``/output`` when the variable is unset or empty).
    * ``entry.txt`` contains the ENTRY string and nothing else: one line
      of exactly 120 characters, with no trailing newline and no extra
      whitespace. Any added newline or character would change the entry
      the judges score, so ``main()`` writes ``build_entry()`` verbatim.
    * The file is written directly (no temporary file, no rename) and
      its mode is set to 0o644 so the grader can read it.

Only the Python standard library is used, so the entry builds and runs
in the grader's minimal environment with no third-party packages.
"""

import os

# The submission text. Frozen verbatim — do not edit a single character:
# the scored entry is this exact 120-character line.
ENTRY = "I ate your sock, kept the coin in my lint trap, and dyed your whites pink — and you still think I'M the broken one here."


def build_entry():
    """Return the bounty entry text, byte-identical to ENTRY.

    The helper exists so the entry is produced in exactly one place:
    ``main()`` writes whatever this function returns, and nothing else
    in the module constructs entry text. Keeping the string in a single
    constant plus a single accessor makes accidental edits (an extra
    space, a trailing newline) easy to spot in review.
    """
    return ENTRY


def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; default to /output so the
    # script also works when run locally without that variable.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write the entry exactly as returned by build_entry(): no newline
    # is appended, so entry.txt holds precisely the 120-character line.
    # Direct write, never atomic rename: a temp file + os.replace
    # would leave entry.txt at mode 0600 and the grader could not read it.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
