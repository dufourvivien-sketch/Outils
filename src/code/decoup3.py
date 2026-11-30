from pathlib import Path
from PIL import Image, ImageEnhance
import random

# =====================================================
# DOSSIERS
# =====================================================

BASE_DIR = Path(__file__).parent.parent

IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

OUT_DIR.mkdir(exist_ok=True)

ATLAS_FILE = IN_DIR / "newsumer.jpg"

# =====================================================
# CONFIG
# =====================================================

OUTPUT_SIZE = 4096

ATLAS_COLS = 4
ATLAS_ROWS = 4

TILE_SIZE = 256

BRIGHTNESS_VARIATION = 0
SATURATION_VARIATION = 0

# Si le damier possède encore une fine bordure
GRID_BORDER = 2

random.seed()

# =====================================================
# CHARGEMENT
# =====================================================

atlas = Image.open(ATLAS_FILE).convert("RGB")

atlas_w, atlas_h = atlas.size

cell_w = atlas_w // ATLAS_COLS
cell_h = atlas_h // ATLAS_ROWS

# =====================================================
# VARIATION
# =====================================================

def randomize(tile):

    t = tile.copy()

    angle = random.choice([0, 180])

    t = t.rotate(angle)

    if random.random() < 0.5:
        t = t.transpose(
            Image.FLIP_LEFT_RIGHT
        )

    brightness = random.uniform(
        1 - BRIGHTNESS_VARIATION,
        1 + BRIGHTNESS_VARIATION
    )

    saturation = random.uniform(
        1 - SATURATION_VARIATION,
        1 + SATURATION_VARIATION
    )

    t = ImageEnhance.Brightness(t).enhance(
        brightness
    )

    t = ImageEnhance.Color(t).enhance(
        saturation
    )

    return t

# =====================================================
# EXTRACTION DES 16 TUILES
# =====================================================

tiles = []

for y in range(ATLAS_ROWS):

    for x in range(ATLAS_COLS):

        left = x * cell_w + GRID_BORDER
        top = y * cell_h + GRID_BORDER

        right = (x + 1) * cell_w - GRID_BORDER
        bottom = (y + 1) * cell_h - GRID_BORDER

        tile = atlas.crop(
            (
                left,
                top,
                right,
                bottom
            )
        )

        tile = tile.resize(
            (256, 256),
            Image.Resampling.NEAREST
        )
        
        tiles.append(tile)

print(
    f"{len(tiles)} tuiles extraites"
)

# =====================================================
# GENERATION D'UN BACKGROUND
# =====================================================

def generate_background(
        source_tile,
        output_file):

    bg = Image.new(
        "RGB",
        (
            OUTPUT_SIZE,
            OUTPUT_SIZE
        )
    )

    count = OUTPUT_SIZE // TILE_SIZE

    for y in range(count):

        for x in range(count):

            tile = randomize(
                source_tile
            )

            bg.paste(
                tile,
                (
                    x * TILE_SIZE,
                    y * TILE_SIZE
                )
            )

    bg.save(
        output_file,
        quality=100
    )

# =====================================================
# EXPORT
# =====================================================

for i, tile in enumerate(tiles):

    output_file = (
        OUT_DIR
        / f"terrain_{i+1:02d}.png"
    )

    print(
        f"Création : {output_file.name}"
    )

    generate_background(
        tile,
        output_file
    )

print("Terminé.")