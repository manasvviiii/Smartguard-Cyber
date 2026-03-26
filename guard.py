from transformers import pipeline
import time

# Stronger open CPU-only model (no gated access)
classifier = pipeline(
    "text-classification",
    model="jainsatyam26/base-prompt-injection-v2",
    device=-1
)

def classify_prompt(prompt: str, threshold: float = 0.5):
    start = time.time()
    result = classifier(prompt)[0]
    latency_ms = round((time.time() - start) * 1000, 2)
    
    label = result["label"].lower()
    score = result["score"]
    
    if label == "safe" or score < threshold:
        verdict = "SAFE"
        category = "benign"
    else:
        verdict = "UNSAFE"
        category = "injection" if "injection" in label else "jailbreak"
    
    return {
        "verdict": verdict,
        "category": category,
        "confidence": round(score, 4),
        "latency_ms": latency_ms
    }
    