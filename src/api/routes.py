"""API routes"""
from fastapi import APIRouter

router = APIRouter(prefix="/api/v1", tags=["v1"])

@router.get("/status")
async def api_status():
    """Get API status"""
    return {"status": "running", "version": "1.0"}
