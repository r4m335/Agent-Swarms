import asyncio
import os
import sys
from dotenv import load_dotenv

# Add the project root to sys.path for proper imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.engine import Orchestrator
from agents.translator.agent import TranslatorAgent
from agents.voice.agent import VoiceGeneratorAgent
from agents.sync.agent import SyncAgent
from agents.subtitle.agent import SubtitleAgent
from agents.compliance.agent import ComplianceAgent

load_dotenv()

async def main():
    # Initialize Orchestrator
    orchestrator = Orchestrator()
    
    # Register Agents
    orchestrator.register_agent(TranslatorAgent())
    orchestrator.register_agent(VoiceGeneratorAgent())
    orchestrator.register_agent(SyncAgent())
    orchestrator.register_agent(SubtitleAgent())
    orchestrator.register_agent(ComplianceAgent())
    
    # Define Pipeline Workflow (Sequential for now)
    orchestrator.add_edge("translator", "voice_generator")
    orchestrator.add_edge("voice_generator", "sync")
    orchestrator.add_edge("sync", "subtitle")
    orchestrator.add_edge("subtitle", "compliance")
    
    # Mock Initial State
    initial_state = {
        "original_script": "Hello! Welcome to our brand new product launch in India.",
        "target_language": "Hindi",
        "tone": "enthusiastic",
        "video_path": "data/inputs/sample.mp4", # Mock path
        "voice_id": "pNInz6obpg8nEByWvBy3"
    }
    
    print("--- Starting Agent Swarm Pipeline ---")
    result = await orchestrator.run(initial_state, start_agent="translator")
    
    print("\n--- Pipeline Final State ---")
    print(f"Status: SUCCESS" if "final_video_path" in result else "Status: FAILED")
    print(f"Translated Script: {result.get('translated_script')}")
    print(f"Audio Path: {result.get('audio_path')}")
    print(f"SRT Path: {result.get('srt_path')}")
    print(f"Compliance Score: {result.get('compliance_score')}")
    print(f"Final Video: {result.get('final_video_path')}")

if __name__ == "__main__":
    asyncio.run(main())
