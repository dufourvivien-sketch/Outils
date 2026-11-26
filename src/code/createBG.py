from PIL import Image
from PIL import ImageEnhance
import random
from pathlib import Path


# Dossiers du projet
BASE_DIR = Path(__file__).parent.parent
IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

ATLAS_PATH = IN_DIR / "planche3.jpg"
OUTPUT_PATH = OUT_DIR / "Prairie_4096_Filtered_V3.png"
TILE_SIZE = 256
ATLAS_GRID = 4

ATLAS_SIZE = 1024
SUB_TILE_SIZE = 64

FINAL_SIZE = 4096

from PIL import Image, ImageEnhance
import random

# ==================================================
# CONFIG
# ==================================================



# Plus petit = plus agressif
BRIGHTNESS_TOLERANCE = 6

# Variations légères
BRIGHTNESS_VARIATION = 0.03
SATURATION_VARIATION = 0.03

# ==================================================
# LUMINOSITE
# ==================================================

def compute_brightness(tile):
    gray = tile.convert("L")
    pixels = list(gray.getdata())
    return sum(pixels) / len(pixels)

# ==================================================
# CHARGEMENT
# ==================================================

atlas = Image.open(ATLAS_PATH).convert("RGB")

# ==================================================
# DECOUPAGE
# ==================================================

tiles = []

for y in range(0, ATLAS_SIZE, SUB_TILE_SIZE):
    for x in range(0, ATLAS_SIZE, SUB_TILE_SIZE):

        tile = atlas.crop(
            (
                x,
                y,
                x + SUB_TILE_SIZE,
                y + SUB_TILE_SIZE
            )
        )

        tiles.append(tile)

print(f"Tuiles extraites : {len(tiles)}")

# ==================================================
# ANALYSE LUMINOSITE
# ==================================================

brightness_values = []

for tile in tiles:
    brightness_values.append(
        compute_brightness(tile)
    )

global_average = (
    sum(brightness_values)
    / len(brightness_values)
)

print(f"Luminosité moyenne : {global_average:.2f}")

# ==================================================
# FILTRAGE
# ==================================================

filtered_tiles = []

for tile, brightness in zip(
    tiles,
    brightness_values
):

    if abs(
        brightness - global_average
    ) <= BRIGHTNESS_TOLERANCE:

        filtered_tiles.append(tile)

print(
    f"Tuiles conservées : {len(filtered_tiles)}"
)

if len(filtered_tiles) == 0:
    raise Exception(
        "Aucune tuile conservée. "
        "Augmente BRIGHTNESS_TOLERANCE."
    )

# ==================================================
# VARIANTES
# ==================================================

all_tiles = []

for tile in filtered_tiles:

    all_tiles.extend([
        tile,
        tile.rotate(90),
        tile.rotate(180),
        tile.rotate(270),
        tile.transpose(Image.FLIP_LEFT_RIGHT),
        tile.transpose(Image.FLIP_TOP_BOTTOM),
    ])

print(
    f"Variantes générées : {len(all_tiles)}"
)

# ==================================================
# CANVAS
# ==================================================

grid_size = FINAL_SIZE // SUB_TILE_SIZE

canvas = Image.new(
    "RGB",
    (FINAL_SIZE, FINAL_SIZE)
)

placed = {}

# ==================================================
# GENERATION
# ==================================================

for gy in range(grid_size):

    for gx in range(grid_size):

        candidates = list(
            range(len(all_tiles))
        )

        neighbours = []

        if gx > 0:
            neighbours.append(
                placed[(gx - 1, gy)]
            )

        if gy > 0:
            neighbours.append(
                placed[(gx, gy - 1)]
            )

        if gx > 0 and gy > 0:
            neighbours.append(
                placed[(gx - 1, gy - 1)]
            )

        if gx < grid_size - 1 and gy > 0:
            key = (gx + 1, gy - 1)

            if key in placed:
                neighbours.append(
                    placed[key]
                )

        for n in neighbours:
            if n in candidates:
                candidates.remove(n)

        if not candidates:
            candidates = list(
                range(len(all_tiles))
            )

        selected = random.choice(
            candidates
        )

        placed[(gx, gy)] = selected

        tile = all_tiles[selected].copy()

        # --------------------------------
        # Luminosité ±3%
        # --------------------------------

        tile = ImageEnhance.Brightness(
            tile
        ).enhance(
            random.uniform(
                1.0 - BRIGHTNESS_VARIATION,
                1.0 + BRIGHTNESS_VARIATION
            )
        )

        # --------------------------------
        # Saturation ±3%
        # --------------------------------

        tile = ImageEnhance.Color(
            tile
        ).enhance(
            random.uniform(
                1.0 - SATURATION_VARIATION,
                1.0 + SATURATION_VARIATION
            )
        )

        canvas.paste(
            tile,
            (
                gx * SUB_TILE_SIZE,
                gy * SUB_TILE_SIZE
            )
        )

# ==================================================
# EXPORT
# ==================================================

canvas.save(
    OUTPUT_PATH,
    quality=100
)

print()
print("================================")
print("Terrain généré avec succès")
print(OUTPUT_PATH)
print(f"{FINAL_SIZE}x{FINAL_SIZE}")
print("================================")