import base64
import re
from pathlib import Path

html_path = Path("index.html")
html = html_path.read_text(encoding="utf-8")

count = 0
def extract_image(match):
    global count
    count += 1
    ext = match.group(1).replace("jpeg", "jpg")
    b64_data = match.group(2)
    filename = f"extracted_img_{count}.{ext}"
    Path(filename).write_bytes(base64.b64decode(b64_data))
    return filename

pattern = r"data:image/(jpeg|jpg|png|webp|gif);base64,([A-Za-z0-9+/=\s]+)"
clean_html = re.sub(pattern, extract_image, html)

Path("index_simplified.html").write_text(clean_html, encoding="utf-8")
print(f"Done! Extracted {count} images and saved index_simplified.html")