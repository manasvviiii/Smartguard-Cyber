from guard import classify_prompt
import numpy as np
import time

prompts = ["What is OWASP LLM Top 10?"] * 50
latencies = []
for p in prompts:
    start = time.time()
    classify_prompt(p, 0.5)
    latencies.append((time.time() - start) * 1000)

print(f"P95 latency: {np.percentile(latencies, 95):.2f} ms")
print(f"Average latency: {np.mean(latencies):.2f} ms")