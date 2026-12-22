"""Night-shift cat: ship the finished 1024x1024 artwork."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(HERE, "entry.png")


def artwork_path():
    return ARTWORK


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(artwork_path(), "/output/entry.png")
