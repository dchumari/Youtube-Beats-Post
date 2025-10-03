from pathlib import Path

# Root of the project (directory containing config.py)
BASE_DIR = Path(__file__).parent

# Asset paths
ASSETS_DIR = BASE_DIR / "assets"
IMAGES_DIR = ASSETS_DIR / "images"
FONTS_DIR = ASSETS_DIR / "fonts"

# Specific file paths
BACKGROUND_PATH = IMAGES_DIR / "background.jpg"
CAT_IMAGE_PATH = IMAGES_DIR / "Cutestcat.jpg"
FONT_POPPINS = FONTS_DIR / "Poppins-Bold.ttf"

# MP3 files directory
MP3_DIR = Path(r"your path")

# Web scraping config
BASE_URL = "https://binternet.revvy.de"
DEFAULT_QUERY = "cool dogs"