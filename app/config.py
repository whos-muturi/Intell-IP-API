from pathlib import Path

from dotenv import load_dotenv
import os

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

GEOIP_DB_PATH = BASE_DIR / "data" / "GeoLite2-City.mmdb"

MAXMIND_LICENSE_KEY = os.getenv("MAXMIND_LICENSE_KEY")

if not GEOIP_DB_PATH.exists():
    raise RuntimeError("GeoLite2-City.mmdb file not found in /data directory")
