# --- Image Editing with Pillow ---
from PIL import Image

img_path = Image.open("SEA.jpg")
img_path.show()
width, height = img_path.size
black_quarter = Image.new('RGB', (width // 2, height // 2), 'black')
img_path.paste(black_quarter, (0, 0))
img_path.show()
img_path.save("new.jpg")