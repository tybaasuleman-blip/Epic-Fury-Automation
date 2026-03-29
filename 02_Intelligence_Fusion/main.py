from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Initialize the Command Center
app = FastAPI(title="Epic Fury: Local Intelligence Fusion")

# Define the data structure for incoming signals
class IntelSignal(BaseModel):
    source: str
    activity: str
    pattern_deviation: bool
    confidence: float

@app.get("/")
async def root():
    return {"status": "Command Center Online", "mode": "Local Simulation"}

@app.post("/fuse")
async def fuse_intelligence(signal: IntelSignal):
    """
    Simulates the AI-driven target identification logic used 
    in the February 2026 operation without requiring an external API.
    """
    
    # 1. Logic Check: Is it a High-Value Target?
    is_target = "Convoy" in signal.activity or "Target" in signal.activity
    
    # 2. Logic Check: Is it a deviation from the 'Pattern of Life'?
    # 3. Logic Check: Is sensor confidence high enough (> 0.8)?
    if is_target and signal.pattern_deviation and signal.confidence > 0.8:
        decision = "CODE_RED: TARGET_LOCKED"
        authorized = True
    else:
        decision = "MONITORING: Routine activity detected."
        authorized = False

    # Log the decision to the terminal for the operator
    print(f"[*] ANALYZING SIGNAL: {signal.activity} | RESULT: {decision}")
    
    return {
        "decision": decision,
        "strike_authorized": authorized,
        "location_metadata": signal.source
    }

if __name__ == "__main__":
    # Start the local server
    print("[!] Launching Epic Fury Fusion Center...")
    uvicorn.run(app, host="127.0.0.1", port=8000)