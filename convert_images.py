import os
from PIL import Image

images_dir = "/home/maralo/Documentos/programing projects/website/images"
image_files = [
    "rag-project.png",
    "promotions-searcher.png",
    "npc-emotions.png"
]

for img_name in image_files:
    png_path = os.path.join(images_dir, img_name)
    jpg_path = os.path.join(images_dir, img_name.replace(".png", ".jpg"))
    
    if os.path.exists(png_path):
        try:
            img = Image.open(png_path)
            rgb_img = img.convert('RGB')
            rgb_img.save(jpg_path)
            print(f"Converted {img_name} to {os.path.basename(jpg_path)}")
            os.remove(png_path)
            print(f"Deleted {img_name}")
        except Exception as e:
            print(f"Error converting {img_name}: {e}")
    else:
        print(f"File not found: {img_name}")
