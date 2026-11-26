import random
from pathlib import Path
from PIL import Image, ImageEnhance

# Dossiers du projet
BASE_DIR = Path(__file__).parent.parent
IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

# Création du dossier out s'il n'existe pas
OUT_DIR.mkdir(exist_ok=True)

# Charger l'image source
img = Image.open(IN_DIR / "bg_spring.jpg").convert("RGBA")

# Taille de l'image source
w, h = img.size

# Nouvelle image 4096x4096
result = Image.new("RGBA", (w * 4, h * 4))

# Répétition 4x4
for y in range(4):
    for x in range(4):
        result.paste(img, (x * w, y * h))

# Sauvegarder
result.save(OUT_DIR / "background_4096.png")

print("Image créée :", result.size)