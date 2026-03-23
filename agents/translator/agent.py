import os
import google.generativeai as genai
from typing import Dict, Any
from core.engine import BaseAgent, AgentResponse
from dotenv import load_dotenv

load_dotenv()

class TranslatorAgent(BaseAgent):
    def __init__(self, name: str = "translator"):
        super().__init__(name)
        api_key = os.getenv("GEMINI_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.model = None

    async def execute(self, state: Dict[str, Any]) -> AgentResponse:
        script = state.get("original_script")
        target_lang = state.get("target_language", "Hindi")
        tone = state.get("tone", "formal")

        if not script:
            return AgentResponse({}, status="error", error="No script found in state.")

        if not self.model:
            return AgentResponse({"translated_script": f"[MOCK TRANSLATION to {target_lang}] {script}"}, status="success")

        prompt = f"""
        Translate the following script into {target_lang}.
        Tone: {tone}
        Context: Indian audience, keep cultural idioms intact but localize them for {target_lang} speakers.
        
        Script:
        {script}
        
        Provide only the translated text.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return AgentResponse({"translated_script": response.text}, status="success")
        except Exception as e:
            return AgentResponse({}, status="error", error=str(e))
