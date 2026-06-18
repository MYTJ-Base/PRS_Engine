# PRS Engine: Principled Reasoning System

## Project Overview
The **Principled Reasoning System (PRS)** is a scientific reasoning engine designed to form hypotheses, test them against evidence, and promote them to principles based on justification rather than statistical patterns. Unlike traditional Large Language Models (LLMs), PRS prioritizes **lineage** and **falsifiability**. Every belief within the system must be traceable to specific observations and independent sources.

### Core Philosophy
- **Continuous Learning:** The engine runs in a perpetual loop of observation, comparison, hypothesis formation, testing, and promotion/demotion.
- **Justification over Explanation:** PRS does not just explain its answers; it justifies them through a recorded path of reasoning.
- **Axiomatic Integrity:** Hardcoded axioms ensure source plurality, specificity, and the distinction between claims and observations.

---

## System Architecture

The project is structured into five core components:

1.  **Reasoning Core (`src/core/`):** The brain of the engine, containing sub-processes for frequency counting, hypothesis formation, testing, conflict detection, and gap scanning.
2.  **Translator Layer (`src/translator/`):** Interfaces with Ollama to translate raw text into structured PRS observations and convert structured responses into natural language.
3.  **Fetcher (`src/fetcher/`):** A module responsible for retrieving evidence from external sources (e.g., Google Scholar, HTTP requests).
4.  **Storage (`src/storage/`):** Manages the persistent Knowledge Base (JSON-based) and the Canonical Vocabulary.
5.  **Knowledge Base (`data/knowledge_base/`):** Persistent storage for all observations, hypotheses, principles, and conflicts.

---

## Directory Structure

```text
PRS_Engine/
├── src/
│   ├── core/              # Reasoning Engine Sub-processes
│   │   ├── engine.py      # Main continuous loop logic
│   │   ├── processor.py   # Implementation of Sub-processes A-E
│   │   └── schemas.py     # Pydantic/Data classes for KB objects
│   ├── translator/        # Ollama Integration
│   │   ├── extractor.py   # Text to Observation extraction
│   │   └── renderer.py    # Protocol to Natural Language
│   ├── fetcher/           # External Data Retrieval
│   │   └── scholarly.py   # Search and retrieval logic
│   ├── storage/           # Persistence Layer
│   │   ├── kb_manager.py  # Knowledge Base CRUD operations
│   │   └── vocabulary.py  # Canonical vocabulary management
│   └── utils/             # Helpers & Logging
├── data/                  # Persistent Data
│   ├── knowledge_base/    # JSON Knowledge Base files
│   └── logs/              # Engine cycle and error logs
├── tests/                 # Unit and Integration Tests
├── docs/                  # Detailed Specifications & Manuals
├── config/                # Environment and Engine configurations
├── main.py                # System Entry Point
└── requirements.txt       # Dependencies
```

---

## Getting Started

### Prerequisites
- **Python 3.10+**
- **Ollama** (running locally with `mistral` and `llama3.1` models)
- **Scholarly Library** (for fetcher functionality)

### Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure your `.env` file for Ollama endpoints and search preferences.

### Build Order
1.  **Phase Zero:** Manual validation of Ollama extraction prompts.
2.  **Phase One:** Knowledge Base manager and basic Fetcher/Extractor.
3.  **Phase Two:** Frequency Counter and Hypothesis Former.
4.  **Phase Three:** Natural Language Query Interface.
5.  **Phase Four:** Full Reasoning Loop (Tester, Detector, Gap Scanner).

---

## License & Confidentiality
*This project is a working document and implementation of the Principled Reasoning System (2026).*
