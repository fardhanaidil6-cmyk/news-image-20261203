# Entry point: copies the pre-rendered front page to /output/entry.png.
# Standard library only. Deterministic: both grader runs write the
# same bytes. The image itself is drawn by build_poster.py at build
# time from poster_data.py; this program only ships it.
# The grader runs `python3 -P -s /bot/main.py`, and -P keeps the
# script's own directory off sys.path, so the sibling path is built
# from __file__ rather than imported.

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The grader collects /output as another user, so the file must be
    # readable by everyone, whatever the container's umask is.
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
