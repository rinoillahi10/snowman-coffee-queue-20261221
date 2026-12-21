"""One Image: A Snowman Waiting in Line for Hot Coffee.

Writes the entry picture to /output/entry.png. The picture is a
1024x1024 JPEG (240 KB, under the 1 MiB cap) shipped beside this
file as snowman.jpg: a snowman last in a single-file queue behind a
penguin, a fox and a reindeer at an outdoor coffee cart, holding an
empty cup and a coin, one melt drip falling, twig foot tapping a
groove in the snow while he waits for the one drink that could
melt him.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "snowman.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
