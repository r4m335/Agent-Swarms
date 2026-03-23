import os
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from typing import Dict, Any, List
import asyncio
import uuid

from core.engine import Orchestrator
from agents.translator.agent import TranslatorAgent
from agents.voice.agent import VoiceGeneratorAgent
from agents.sync.agent import SyncAgent
from agents.subtitle.agent import SubtitleAgent
from agents.compliance.agent import ComplianceAgent

app = FastAPI(title="Agent Swarm Dashboard")

# In-memory storage for job status
jobs: Dict[str, Dict[str, Any]] = {}

class PipelineRequest(BaseModel):
    script: str
    target_language: str = "Hindi"
    tone: str = "enthusiastic"

class ApiResponse(BaseModel):
    status: str
    message: str
    data: Dict[str, Any] = {}

@app.get("/health", response_model=ApiResponse)
async def health_check():
    return ApiResponse(status="healthy", message="Agent Swarm Server is running", data={"version": "0.1.0"})

@app.post("/api/run", response_model=Dict[str, str])
async def run_pipeline(request: PipelineRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())
    jobs[job_id] = {"status": "pending", "progress": [], "result": {}}
    
    background_tasks.add_task(execute_pipeline, job_id, request)
    return {"job_id": job_id}

@app.get("/api/job/{job_id}")
async def get_job_status(job_id: str):
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs[job_id]

async def execute_pipeline(job_id: str, request: PipelineRequest):
    orchestrator = Orchestrator()
    
    # Custom runner to update job progress in real-time
    jobs[job_id]["status"] = "running"
    
    # Register agents
    orchestrator.register_agent(TranslatorAgent())
    orchestrator.register_agent(VoiceGeneratorAgent())
    orchestrator.register_agent(SyncAgent())
    orchestrator.register_agent(SubtitleAgent())
    orchestrator.register_agent(ComplianceAgent())
    
    orchestrator.add_edge("translator", "voice_generator")
    orchestrator.add_edge("voice_generator", "sync")
    orchestrator.add_edge("sync", "subtitle")
    orchestrator.add_edge("subtitle", "compliance")
    
    # Override orchestrator printing to capture logs if needed
    # For now, we'll manually update progress in this background task
    
    initial_state = {
        "original_script": request.script,
        "target_language": request.target_language,
        "tone": request.tone,
        "video_path": "data/inputs/sample.mp4" # Mock
    }
    
    try:
        # For MVP dashboard, we'll just run the whole thing
        # In a real app, we'd emit events per agent
        result = await orchestrator.run(initial_state, start_agent="translator")
        
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["result"] = result
        # Capture agent history from state
        jobs[job_id]["progress"] = orchestrator.state.history
    except Exception as e:
        jobs[job_id]["status"] = "failed"
        jobs[job_id]["error"] = str(e)

# Serve static files
os.makedirs("static", exist_ok=True)
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
