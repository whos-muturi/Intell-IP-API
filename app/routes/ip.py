from fastapi import APIRouter, Query, HTTPException
from app.services.geoip import geoip_service

router = APIRouter()

@router.get("/ip/intel")
def ip_intelligence(ip: str = Query(..., description="IPv4 or IPv6 address")):
    """
    Public endpoint for IP intelligence.
    """
    geo = geoip_service.lookup(ip)

    if geo is None:
        raise HTTPException(status_code=400, detail="Invalid IP address or lookup failed")

    return {
        "ip": ip,
        "geo": geo
    }
