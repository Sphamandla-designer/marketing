# Converts rendered PNGs to upload-ready JPGs (q94, 4:4:4 chroma keeps small text crisp).
import glob, os
from PIL import Image
for f in [f for f in glob.glob('export/*/*.png') + glob.glob('export/*.png') if '/banners/' not in f]:  # banners stay PNG (Facebook recommends PNG for covers with text)
    im = Image.open(f).convert('RGB')
    if 'contact-sheet' in f: im.thumbnail((1750, 3200))
    im.save(f[:-4] + '.jpg', quality=94, subsampling=0, optimize=True); os.remove(f)
