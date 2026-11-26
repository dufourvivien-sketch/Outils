import random
from pathlib import Path
from PIL import Image, ImageEnhance

# Dossiers du projet
BASE_DIR = Path(__file__).parent.parent
IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

# Création du dossier out s'il n'existe pas
OUT_DIR.mkdir(exist_ok=True)

# Chargement de l'image source
img_path = IN_DIR / "herbe.jpg"

print(f"Chargement : {img_path}")

img = Image.open(img_path).convert("RGB")

w, h = img.size
tile_size = 1024
count = 2

random.seed(42)

print(f"Image : {w}x{h}")
print(f"Génération de {count} tuiles...\n")

for i in range(count):
    x = random.randint(0, max(0, w - tile_size))
    y = random.randint(0, max(0, h - tile_size))

    tile = img.crop((x, y, x + tile_size, y + tile_size))

    # légère variation de luminosité
    factor = random.uniform(0.95, 1.05)
    tile = ImageEnhance.Brightness(tile).enhance(factor)

    output_file = OUT_DIR / f"grass_back_{i:02d}.png"
    tile.save(output_file)

    print(f"✅ Tuile {i:02d} créée : {output_file.name}")

print("\n🎉 Génération terminée !")