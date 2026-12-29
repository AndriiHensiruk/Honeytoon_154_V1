
import base64
import mimetypes
import re
from pathlib import Path

BASE_DIR = Path(__file__).parent
HTML_FILE = BASE_DIR / "index.html"
ASSETS_DIR = BASE_DIR / "assets"
OUTPUT_FILE = BASE_DIR / "Honeytoon_Base64.html"

html = HTML_FILE.read_text(encoding="utf-8")

# Знаходимо всі шляхи виду assets/image.png
asset_paths = set(re.findall(
    r"""assets/[A-Za-z0-9_\-./]+\.(?:png|jpg|jpeg|webp|gif|svg)""",
    html,
    flags=re.IGNORECASE
))

if not asset_paths:
    raise SystemExit("Не знайдено посилань на зображення assets/")

for relative_path in sorted(asset_paths):
    file_path = BASE_DIR / relative_path

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Не знайдено файл: {file_path}"
        )

    mime_type, _ = mimetypes.guess_type(file_path.name)

    if not mime_type:
        raise ValueError(
            f"Не вдалося визначити формат: {file_path.name}"
        )

    encoded = base64.b64encode(
        file_path.read_bytes()
    ).decode("ascii")

    data_uri = f"data:{mime_type};base64,{encoded}"

    html = html.replace(relative_path, data_uri)

    print(f"Вбудовано: {file_path.name}")

OUTPUT_FILE.write_text(html, encoding="utf-8")

size_mb = OUTPUT_FILE.stat().st_size / (1024 * 1024)

print("\nГотово!")
print(f"Файл: {OUTPUT_FILE.name}")
print(f"Розмір: {size_mb:.2f} MB")

if size_mb > 5:
    print("УВАГА: файл перевищує ліміт 5 MB!")
else:
    print("Файл відповідає ліміту 5 MB.")
