# Agent Swarms

**Creative Production Operating System for Multilingual India**

Agent Swarms is a vertical SaaS orchestration layer built for highly complex multi-language video dubbing and adaptation. It moves beyond literal translation by utilizing specialized agent swarms that handle cultural context, tone preservation, and regional compliance.

## 🚀 Features

- **Multi-Language Script Engine**: Context-aware translation for Hindi, Tamil, Telugu, Malayalam, Kannada, and Bengali.
- **Agent Orchestration**: DAG-based workflow engine that coordinates specialized agents.
- **Regional Compliance**: Integrated ASCI (Advertising Standards Council of India) validation.
- **Voice & Sync**: Controllable synthetic voice generation and automated FFmpeg-based audio/video synchronization.
- **Modern Dashboard**: Premium glassmorphism UI for real-time pipeline monitoring.

## 🛠️ Project Structure

- `core/`: Direct Acyclic Graph (DAG) orchestration engine.
- `agents/`: Specialized AI agents (Translator, Voice, Sync, Subtitle, Compliance).
- `layers/`: Pipeline logic for Ingestion, Orchestration, Validation, and Delivery.
- `static/`: Modern Vanilla JS dashboard.
- `data/`: Inbound assets and generated outputs.

## 🏁 Quick Start

### 1. Prerequisites
- Python 3.9+
- FFmpeg installed in your system PATH.

### 2. Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Configure API Keys (Gemini, ElevenLabs, etc.)
cp .env.template .env # Update with your keys
```

### 3. Run the Pipeline
**CLI Mode:**
```bash
python main.py
```

**Web Dashboard Mode:**
```bash
python server.py
```
Then navigate to `http://localhost:8000`.

## 📈 Roadmap
- **Phase 2**: Multi-language batch processing & Enhanced Compliance score.
- **Phase 3**: AI-driven Lip-Sync (Wav2Lip) adaptation.
- **Phase 4**: Fine-tuned Indian linguistic datasets.

## 📄 License
MIT
