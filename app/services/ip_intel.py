import geoip2.database
from app.config import GEOIP_DB_PATH

class GeoIPService:
    """
    Handles all GeoLite2 lookups.
    This class is intentionally isolated so it can later be swapped
    with a paid MaxMind database without changing the rest of the app.
    """

    def __init__(self):
        self.reader = geoip2.database.Reader(GEOIP_DB_PATH)

    def lookup(self, ip: str) -> dict | None:
        """
        Performs a GeoIP lookup.
        Returns structured geo data or None if lookup fails.
        """
        try:
            response = self.reader.city(ip)
            return {
                "country": response.country.name,
                "country_code": response.country.iso_code,
                "city": response.city.name,
                "latitude": response.location.latitude,
                "longitude": response.location.longitude,
                "timezone": response.location.time_zone
            }
        except Exception:
            return None


geoip_service = GeoIPService()
