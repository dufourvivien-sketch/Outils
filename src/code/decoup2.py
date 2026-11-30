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

CUT_SIZE = 64

BRIGHTNESS_VARIATION = 0.00
SATURATION_VARIATION = 0.01

SPRING_BRIGHTNESS = 1.03
SPRING_SATURATION = 1.04

SUMMER_BRIGHTNESS = 0.97
SUMMER_SATURATION = 0.96

random.seed()

# =====================================================
# LUMINOSITE
# =====================================================

def get_luminance(img):

    pixels = img.convert("RGB").getdata()

    total = 0

    for r, g, b in pixels:
        total += (r + g + b) / 3

    return total / len(pixels)

# =====================================================
# CHARGEMENT
# =====================================================

atlas = Image.open(ATLAS_FILE).convert("RGB")

atlas_w, atlas_h = atlas.size

tiles_data = []

# =====================================================
# DECOUPAGE 64x64
# =====================================================

for y in range(0, atlas_h, CUT_SIZE):

    for x in range(0, atlas_w, CUT_SIZE):

        tile = atlas.crop(
            (
                x,
                y,
                x + CUT_SIZE,
                y + CUT_SIZE
            )
        )

        lum = get_luminance(tile)

        tiles_data.append(
            (lum, tile)
        )

print(
    f"{len(tiles_data)} tuiles trouvées."
)

# =====================================================
# TRI CLAIR / FONCE
# =====================================================

tiles_data.sort(
    key=lambda t: t[0]
)

mid = len(tiles_data) // 2

summer_tiles = [
    tile
    for _, tile
    in tiles_data[:mid]
]

spring_tiles = [
    tile
    for _, tile
    in tiles_data[mid:]
]

print(
    f"Printemps : {len(spring_tiles)}"
)

print(
    f"Été : {len(summer_tiles)}"
)

# =====================================================
# VARIATION
# =====================================================

def randomize(
    tile,
    brightness_factor,
    saturation_factor
):

    t = tile.copy()

    angle = random.choice(
        [0, 90, 180, 270]
    )

    t = t.rotate(angle)

    if random.random() < 0.5:
        t = t.transpose(
            Image.FLIP_LEFT_RIGHT
        )

    b = random.uniform(
        1 - BRIGHTNESS_VARIATION,
        1 + BRIGHTNESS_VARIATION
    )

    s = random.uniform(
        1 - SATURATION_VARIATION,
        1 + SATURATION_VARIATION
    )

    t = ImageEnhance.Brightness(t).enhance(
        brightness_factor * b
    )

    t = ImageEnhance.Color(t).enhance(
        saturation_factor * s
    )

    return t

# =====================================================
# GENERATION
# =====================================================

def build_background(
    tile_pool,
    output_name,
    brightness_factor,
    saturation_factor
):

    bg = Image.new(
        "RGB",
        (OUTPUT_SIZE, OUTPUT_SIZE)
    )

    count = OUTPUT_SIZE // CUT_SIZE

    for y in range(count):

        for x in range(count):

            tile = random.choice(
                tile_pool
            )

            tile = randomize(
                tile,
                brightness_factor,
                saturation_factor
            )

            bg.paste(
                tile,
                (
                    x * CUT_SIZE,
                    y * CUT_SIZE
                )
            )

    output_file = OUT_DIR / output_name

    bg.save(
        output_file,
        quality=100
    )

    print(
        f"Créé : {output_file}"
    )

# =====================================================
# EXPORT
# =====================================================

build_background(
    spring_tiles,
    "spring.png",
    SPRING_BRIGHTNESS,
    SPRING_SATURATION
)

build_background(
    summer_tiles,
    "summer.png",
    SUMMER_BRIGHTNESS,
    SUMMER_SATURATION
)

print("Terminé.")