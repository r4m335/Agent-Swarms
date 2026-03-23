import os
import srt
from datetime import timedelta
from typing import Dict, Any, List
from core.engine import BaseAgent, AgentResponse

class SubtitleAgent(BaseAgent):
    def __init__(self, name: str = "subtitle"):
        super().__init__(name)

    async def execute(self, state: Dict[str, Any]) -> AgentResponse:
        translated_text = state.get("translated_script")
        output_dir = "data/outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        srt_path = os.path.join(output_dir, f"subs_{state.get('target_language', 'hi')}.srt")

        if not translated_text:
            return AgentResponse({}, status="error", error="No translated text for subtitles.")

        # Simple logic to convert text to a single SRT entry for now
        # In Phase 2, this will handle timing from the script/video
        subs = [
            srt.Subtitle(
                index=1,
                start=timedelta(seconds=0),
                end=timedelta(seconds=10), # Placeholder duration
                content=translated_text
            )
        ]
        
        with open(srt_path, "w", encoding="utf-8") as f:
            f.write(srt.compose(subs))

        return AgentResponse({"srt_path": srt_path}, status="success")
