"""FastAPI application main entry point"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Tuny-AI API",
    description="API for Tuny-AI - Future of AI from Burkina Faso",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str

class PredictionRequest(BaseModel):
    """Prediction request model"""
    features: List[float]

class PredictionResponse(BaseModel):
    """Prediction response model"""
    prediction: Any
    confidence: float

@app.get("/", tags=["Health"])
async def root():
    """Root endpoint"""
    return {"message": "Welcome to Tuny-AI API"}

@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version="0.1.0"
    )

@app.get("/info", tags=["Info"])
async def get_info():
    """Get API information"""
    return {
        "name": "Tuny-AI API",
        "version": "0.1.0",
        "description": "API for AI models from Burkina Faso",
        "endpoints": {
            "health": "/health",
            "predict": "/predict",
            "models": "/models"
        }
    }

@app.post("/predict", response_model=PredictionResponse, tags=["Predictions"])
async def predict(request: PredictionRequest):
    """Make a prediction"""
    # Placeholder implementation
    return PredictionResponse(
        prediction="placeholder",
        confidence=0.95
    )

@app.get("/models", tags=["Models"])
async def list_models():
    """List available models"""
    return {
        "models": [
            "random_forest",
            "gradient_boosting"
        ]
    }

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    return {
        "error": exc.detail,
        "status_code": exc.status_code
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("API_PORT", 8000))
    host = os.getenv("API_HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)
