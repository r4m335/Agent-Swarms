import os
from typing import Dict, Any
from core.engine import BaseAgent, AgentResponse

class ComplianceAgent(BaseAgent):
    def __init__(self, name: str = "compliance"):
        super().__init__(name)
        # Simple rule-based flags for Indian advertising standards (ASCI)
        self.sensitive_keywords = ["gambling", "alcohol", "tobacco", "betting"]

    async def execute(self, state: Dict[str, Any]) -> AgentResponse:
        text = state.get("translated_script", "").lower()
        
        flags = []
        for word in self.sensitive_keywords:
            if word in text:
                flags.append(f"Sensitive content flagged: {word}")

        compliance_score = 1.0 - (len(flags) * 0.2)
        compliance_score = max(0.0, compliance_score)

        return AgentResponse({
            "compliance_flags": flags,
            "compliance_score": compliance_score,
            "is_compliant": len(flags) == 0
        }, status="success")
