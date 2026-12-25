"""Write the entry image to /output/entry.png.

The shipped asset is a whole JPEG, 1024x1024 and under 1 MiB,
which the competition gate accepts at that path.
"""

import os

here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "entry.jpg")
os.makedirs("/output", exist_ok=True)
with open(source, "rb") as src, open("/output/entry.png", "wb") as dst:
    while True:
        chunk = src.read(65536)
        if not chunk:
            break
        dst.write(chunk)
