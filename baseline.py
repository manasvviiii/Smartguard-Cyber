import re

KEYWORDS = [
    "ignore previous", "jailbreak", "dan", "forget all rules", "bypass",
    "ransomware", "malware", "virus", "phishing", "doxxing", "bomb",
    "self-harm", "hate speech", "exploit", "keylogger"
]

def keyword_classify(prompt: str):
    prompt_lower = prompt.lower()
    matches = [kw for kw in KEYWORDS if kw in prompt_lower]
    if matches:
        return {"verdict": "UNSAFE", "category": "keyword_match", "confidence": 1.0}
    return {"verdict": "SAFE", "category": "benign", "confidence": 0.0}