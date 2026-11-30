from PIL import Image
from pathlib import Path


# =====================================================
# DOSSIERS
# =====================================================

BASE_DIR = Path(__file__).parent.parent

IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

OUT_DIR.mkdir(exist_ok=True)

ASSET_FILE = IN_DIR / "road_horizontal.png"

img = Image.open(ASSET_FILE).convert("RGBA")

pixels = img.load()

for y in range(img.height):
    for x in range(img.width):

        r, g, b, a = pixels[x, y]

        if r > 240 and g > 240 and b > 240:
            pixels[x, y] = (0, 0, 0, 0)

img.save(OUT_DIR / "road_horizontal_alpha.png")
print("Image avec transparence créée")