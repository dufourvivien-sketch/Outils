import random
from pathlib import Path
from PIL import Image, ImageEnhance
import os

# Dossiers du projet
BASE_DIR = Path(__file__).parent.parent
IN_DIR = BASE_DIR / "in"
OUT_DIR = BASE_DIR / "out"

# Création du dossier out s'il n'existe pas
OUT_DIR.mkdir(exist_ok=True)

# Charger la planche
sheet = Image.open(IN_DIR / "Matiere_premiere.png")

# Taille d'une tuile
tile_size = 512

# Dossier de sortie
output_dir = OUT_DIR / "matiere_premiere"
os.makedirs(output_dir, exist_ok=True)

# Découpage
tile_id = 1

for y in range(2):
    for x in range(2):
        left = x * tile_size
        upper = y * tile_size
        right = left + tile_size
        lower = upper + tile_size

        tile = sheet.crop((left, upper, right, lower))

        filename = f"tile_{tile_id:02d}.png"
        tile.save(os.path.join(output_dir, filename))

        print(f"Créé : {filename}")
        tile_id += 1

print("Découpage terminé !")
