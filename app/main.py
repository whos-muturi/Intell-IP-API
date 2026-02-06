from fastapi import FastAPI
from app.routes.ip import router as ip_router

app = FastAPI(
    title="IP Intelligence API",
    version="1.0.0",
    description="Production-ready IP intelligence service"
)

app.include_router(ip_router, prefix="/v1")

@app.get("/")
def health_check():
    """
    Health check endpoint.
    Used by load balancers and monitoring systems.
    """
    return {"status": "ok"}
