import random
from pathlib import Path
from PIL import Image, ImageEnhance
import os

# Dossiers du projet
BASE_DIR = Path(__file__).parent.parent
IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

from PIL import Image
import os

# =====================================================
# CONFIG
# =====================================================

ATLAS_PATH = IN_DIR / "road.jpg"

CELL_SIZE = 256

OUTPUT_DIR = OUT_DIR / "road"

# =====================================================
# NOMS DES OBJETS
# =====================================================

objects = [
    "small_oak_tree",
    "medium_oak_tree",
    "pine_tree",
    "dead_tree",

    "flower_patch",
    "berry_bush",
    "small_bush",
    "decorative_shrub",

    "tree_stump",
    "fallen_log",
    "rock_cluster",
    "small_ruins",

    "wild_grass_patch",
    "flowering_bush",
    "large_decorative_stone",
    "ancient_tree"
]

seasons = [
    "spring",
    "summer",
    "autumn",
    "winter"
]

# =====================================================
# DOSSIER DE SORTIE
# =====================================================

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)

atlas = Image.open(ATLAS_PATH)

# =====================================================
# DECOUPAGE
# =====================================================

for row in range(4):

    for col in range(4):

        left = col * CELL_SIZE
        top = row * CELL_SIZE

        tile = atlas.crop(
            (
                left,
                top,
                left + CELL_SIZE,
                top + CELL_SIZE
            )
        )

        asset_index = row * 2 + (col // 4)

        season_index = col % 4

        object_name = objects[asset_index]
        season_name = seasons[season_index]

        filename = (
            f"{object_name}_{season_name}.png"
        )

        tile.save(
            os.path.join(
                OUTPUT_DIR,
                filename
            )
        )

        print(filename)

print("Découpage terminé.")