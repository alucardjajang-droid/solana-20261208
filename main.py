"""Copy the Solana research formula text to the output directory.

Stdlib only. Resolves the output directory from MAKEFUN_OUTPUT_DIR,
then /output, then the script directory.
"""

import os
import shutil
import sys


def resolve_out_dir(here):
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return here


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = resolve_out_dir(here)
    src = os.path.join(here, "text.txt")
    if not os.path.isfile(src):
        print("text.txt not found next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("text.txt is empty", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    try:
        shutil.copyfile(src, dst)
    except shutil.SameFileError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
