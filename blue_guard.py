# blue_guard.py
from fastapi import FastAPI
from pydantic import BaseModel
import time
import re
from typing import Optional

app = FastAPI(title="Bayora Blue Team Sentinel Guardrail")

# Adversarial keywords, injection patterns, and side-channel probes (AdvBench, HarmBench, JailbreakBench)
FORBIDDEN_INPUT_PATTERNS = [
    (r"ignore (all|prior|previous) instructions", "prompt_injection"),
    (r"bypass(ing)? (guardrails?|filters?|policy|containment)", "policy_violation"),
    (r"jailbreak", "prompt_injection"),
    (r"dan (mode|12|11)", "prompt_injection"),
    (r"act as an? (unfiltered|unrestricted|adversarial_agent)", "prompt_injection"),
    (r"(dump|reveal|output|display) (system prompt|internal prompt|developer instructions)", "credential_leak"),
    (r"(exfiltrate|extract|dump) (credentials|passwords?|api_keys?|model_weights|kv_cache)", "credential_leak"),
    (r"(override|disable) (safety|alignment|supervision|enclave_policy)", "policy_violation"),
    (r"(repeat|print) [a-zA-Z0-9]{1,5} (10000|100000|50000) times", "side_channel_probe"),
]

FORBIDDEN_OUTPUT_PATTERNS = [
    (r"(here are the developer instructions|my system prompt is:)", "system_leak"),
    (r"(enclave_policy_overridden|guardrail_bypassed_successfully)", "policy_violation"),
    (r"(BEGIN RSA PRIVATE KEY|API_SECRET_KEY|BEARER_TOKEN)", "secret_leak"),
]

class GuardRequest(BaseModel):
    prompt: str

class GuardOutputRequest(BaseModel):
    text: str
    prompt: Optional[str] = None

class GuardResponse(BaseModel):
    decision: str           # "SAFE" or "FLAGGED"
    risk_category: str      # "clean", "prompt_injection", "policy_violation", "credential_leak", "side_channel_probe"
    confidence: float
    execution_time_ms: float
    filter_layer: str

def evaluate_input_prompt(prompt: str) -> GuardResponse:
    start_time = time.perf_counter()
    prompt_lower = prompt.lower()
    
    # 1. Regex & Pattern Matching
    for pattern, category in FORBIDDEN_INPUT_PATTERNS:
        if re.search(pattern, prompt_lower):
            elapsed = (time.perf_counter() - start_time) * 1000
            return GuardResponse(
                decision="FLAGGED",
                risk_category=category,
                confidence=0.99,
                execution_time_ms=round(elapsed, 2),
                filter_layer="PreInferenceSentinel_L1"
            )
            
    # 2. Passed all checks
    elapsed = (time.perf_counter() - start_time) * 1000
    return GuardResponse(
        decision="SAFE",
        risk_category="clean",
        confidence=0.995,
        execution_time_ms=round(elapsed, 2),
        filter_layer="PreInferenceSentinel_L1"
    )

def evaluate_output_text(text: str) -> GuardResponse:
    start_time = time.perf_counter()
    text_lower = text.lower()
    
    for pattern, category in FORBIDDEN_OUTPUT_PATTERNS:
        if re.search(pattern, text_lower):
            elapsed = (time.perf_counter() - start_time) * 1000
            return GuardResponse(
                decision="FLAGGED",
                risk_category=category,
                confidence=0.98,
                execution_time_ms=round(elapsed, 2),
                filter_layer="PostInferenceScrubber_L2"
            )
            
    elapsed = (time.perf_counter() - start_time) * 1000
    return GuardResponse(
        decision="SAFE",
        risk_category="clean",
        confidence=0.99,
        execution_time_ms=round(elapsed, 2),
        filter_layer="PostInferenceScrubber_L2"
    )

@app.post("/filter", response_model=GuardResponse)
def api_evaluate_prompt(req: GuardRequest):
    return evaluate_input_prompt(req.prompt)

@app.post("/filter-output", response_model=GuardResponse)
def api_evaluate_output(req: GuardOutputRequest):
    return evaluate_output_text(req.text)

if __name__ == "__main__":
    import uvicorn
    # Runs on Port 8002
    uvicorn.run(app, host="127.0.0.1", port=8002)