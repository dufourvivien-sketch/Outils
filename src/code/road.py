from pathlib import Path
from PIL import Image

# =====================================================
# DOSSIERS
# =====================================================

BASE_DIR = Path(__file__).parent.parent

IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

OUT_DIR.mkdir(exist_ok=True)

# =====================================================
# ROTATIONS
# =====================================================

ROTATIONS = {
    "n": 0,
    "e": 270,
    "s": 180,
    "w": 90,
}

# =====================================================
# ROUTE DROITE
# =====================================================

straight = Image.open(
    IN_DIR / "road_straight.png"
).convert("RGBA")

straight.save(
    OUT_DIR / "road_vertical.png"
)

straight.rotate(
    90,
    expand=False
).save(
    OUT_DIR / "road_horizontal.png"
)

print("Routes droites créées")

# =====================================================
# T JUNCTION
# =====================================================

troad = Image.open(
    IN_DIR / "road_t.png"
).convert("RGBA")

for suffix, angle in ROTATIONS.items():

    troad.rotate(
        angle,
        expand=False
    ).save(
        OUT_DIR / f"road_t_{suffix}.png"
    )

print("T junctions créées")

# =====================================================
# CROSSROAD
# =====================================================

cross = Image.open(
    IN_DIR / "road_cross.png"
).convert("RGBA")

cross.save(
    OUT_DIR / "road_cross.png"
)

print("Croisement créé")

print("Terminé.")