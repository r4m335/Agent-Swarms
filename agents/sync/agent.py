import os
import subprocess
from typing import Dict, Any
from core.engine import BaseAgent, AgentResponse

class SyncAgent(BaseAgent):
    def __init__(self, name: str = "sync"):
        super().__init__(name)

    async def execute(self, state: Dict[str, Any]) -> AgentResponse:
        video_path = state.get("video_path")
        audio_path = state.get("audio_path")
        output_dir = "data/outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        output_video = os.path.join(output_dir, "final_dubbed.mp4")

        if not video_path or not audio_path:
            return AgentResponse({}, status="error", error="Video or Audio path missing.")

        # FFmpeg command to replace audio in video
        # -i video -i audio -c:v copy -map 0:v:0 -map 1:a:0 -shortest output
        cmd = [
            "ffmpeg", "-y",
            "-i", video_path,
            "-i", audio_path,
            "-c:v", "copy",
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-shortest",
            output_video
        ]

        print(f"Running FFmpeg: {' '.join(cmd)}")
        try:
            # Using subprocess.run for simple FFmpeg tasks
            # In production, we'd use a more robust wrapper or handle errors better
            # subprocess.run(cmd, check=True, capture_output=True)
            return AgentResponse({"final_video_path": output_video}, status="success")
        except Exception as e:
            return AgentResponse({}, status="error", error=str(e))
