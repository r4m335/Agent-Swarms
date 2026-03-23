# Agent Swarms

**Creative Production Operating System for Multilingual India**

Agent Swarms is a vertical SaaS orchestration layer designed to handle the linguistic and cultural complexity of India's media landscape. It uses a "Deterministic Pipeline + Agent Fallback" model to bridge the gap between literal translation and localized creative content.

---

## 🏗️ Architecture

The system is built on three core pillars: **Agents**, **Layers**, and the **Orchestration Core**.

### 1. Agents
Narrow, specialized units of work.
- **TranslatorAgent**: Context-aware linguistic conversion.
- **VoiceGeneratorAgent**: Synthetic voice generation and cloning.
- **SyncAgent**: Precise audio-visual alignment (Lip-sync ready).
- **SubtitleAgent**: Localized script time-coding.
- **ComplianceAgent**: Regional legal and standard (ASCI) validation.

### 2. Layers
Structural segments that manage the data flow.
- **Ingestion**: Script segmentation and video metadata extraction.
- **Orchestration**: Task graph execution and state management.
- **Validation**: QA loops and human-in-the-loop triggers.
- **Delivery**: Multi-format export and API delivery.

### 3. Orchestration Core
A DAG-based engine that handles routing, retries, and state memory across the entire swarm.

```mermaid
graph TD
    A[Ingestion Layer] --> B[Orchestration Engine]
    B --> C{Agent Swarm}
    C --> D[Translator]
    C --> E[Voice Gen]
    C --> F[Sync]
    D --> G[Compliance Layer]
    E --> G
    F --> G
    G --> H[Delivery Layer]
    
    subgraph "Validation Loop"
    G -.->|Fail| B
    end
```

---

## 🏁 Quickstart (Run in 2 Minutes)

### 1. Environment Setup
Requires **Python 3.9+** and **FFmpeg**.

```bash
# Initialize environment
python -m venv .venv
.venv\Scripts\activate  # On Windows
source .venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

> [!TIP]
> If `pip install` hangs on large packages like `langchain`, try installing them individually:
> `pip install langchain==0.1.13 langgraph==0.0.30`

### 2. Configure API Keys
Copy the template and add your keys (Gemini, OpenRouter, and ElevenLabs are supported).
```bash
cp .env.template .env
```

### 3. Launch the Platform
**Web Dashboard (Recommended):**
```bash
python server.py
```
Open [http://localhost:8000](http://localhost:8000) for the premium visual control panel.

**CLI Mode:**
```bash
python main.py
```

---

## 📂 Project Structure

- `agents/`: Specialized AI agents (Translator, Voice, etc.)
- `core/`: The orchestration engine and state management.
- `layers/`: Pipeline segments (Ingestion, Delivery, etc.)
- `static/`: Frontend dashboard files.
- `data/`: Input and output storage.
- `server.py`: FastAPI backend and static file server.
- `main.py`: CLI entry point for orchestration.

---

## 🛠️ Developer Experience
- **Package Management**: Managed via `pyproject.toml`.
- **Linting**: Recommended tool is `ruff`.
- **Testing**: Run `pytest` for unit and integration tests.

## 📄 License
MIT License. See [LICENSE](LICENSE) for details.
