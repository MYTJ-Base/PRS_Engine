"""System entry point for the PRS Engine.

Run the perpetual reasoning cycle:
1. Observe (fetch data)
2. Compare (frequency counting)
3. Hypothesize (form hypotheses)
4. Test (validate hypotheses)
5. Promote/Demote (update principles)
6. Detect conflicts and gaps
"""

from src.core.engine import ReasoningEngine
from config.settings import OLLAMA_BASE_URL

def main():
    """Main entry point for the PRS Engine."""
    print("Initializing PRS Engine...")
    print(f"Ollama Base URL: {OLLAMA_BASE_URL}")
    
    engine = ReasoningEngine()
    # engine.run_cycle()
    print("PRS Engine ready.")

if __name__ == '__main__':
    main()
