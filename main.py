"""Entry for make.fun: Loaf Achieved.

Writes the entry image (1024x1024 JPEG, under 1 MiB) to
/output/entry.png. The picture was generated for this entry in
the build session and ships in this repository as loaf.jpg.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    src = os.path.join(here, "loaf.jpg")
    assert 0 < os.path.getsize(src) <= 1048576, os.path.getsize(src)
    shutil.copyfile(src, "/output/entry.png")
    assert os.path.getsize("/output/entry.png") == os.path.getsize(src)


if __name__ == "__main__":
    main()
