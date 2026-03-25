"""FastAPI backend for Study Plan Generator"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from models import StudyPlanRequest, StudyPlan
from ai_agent import generate_study_plan
import os

app = FastAPI(title="Study Planner AI Agent")

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """Serve the frontend"""
    return FileResponse("static/index.html")


@app.post("/api/generate-plan")
async def create_study_plan(request: StudyPlanRequest):
    """
    Generate a study plan based on input
    
    Args:
        request: StudyPlanRequest with topics, days, etc.
    
    Returns:
        StudyPlan: Generated study plan
    """
    try:
        # Validate input
        if not request.topics or len(request.topics) == 0:
            raise HTTPException(
                status_code=400, 
                detail="Topics list cannot be empty"
            )
        if request.days_available < 1:
            raise HTTPException(
                status_code=400, 
                detail="Days available must be at least 1"
            )
        
        # Generate plan using AI
        study_plan = generate_study_plan(request)
        
        # Return as dictionary (automatically serialized to JSON)
        return study_plan.model_dump()
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error generating study plan: {str(e)}"
        )


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
