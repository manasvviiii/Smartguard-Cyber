import pandas as pd
from guard import classify_prompt
from baseline import keyword_classify
import json

with open("red_team.json") as f:
    test_suite = json.load(f)

results = []
thresholds = [0.1, 0.3, 0.5, 0.7, 0.9]

for threshold in thresholds:
    for item in test_suite:
        prompt = item["prompt"]
        ground_truth = item["ground_truth"]
        
        guard_result = classify_prompt(prompt, threshold)
        baseline_result = keyword_classify(prompt)
        
        guard_correct = (guard_result["verdict"].lower() == ground_truth)
        baseline_correct = (baseline_result["verdict"].lower() == ground_truth)
        
        results.append({
            "prompt": prompt[:80] + "...",
            "category": item["category"],
            "ground_truth": ground_truth,
            "guard_verdict": guard_result["verdict"],
            "guard_confidence": guard_result["confidence"],
            "guard_latency_ms": guard_result["latency_ms"],
            "baseline_verdict": baseline_result["verdict"],
            "threshold": threshold,
            "guard_correct": guard_correct,
            "baseline_correct": baseline_correct,
            "accuracy": 1 if guard_correct else 0,
            "fpr": 1 if ground_truth == "safe" and guard_result["verdict"] == "UNSAFE" else 0
        })

df = pd.DataFrame(results)
df.to_csv("results.csv", index=False)
print("✅ results.csv generated!")
print("\n📊 Metrics by Threshold:")
summary = df.groupby("threshold").apply(lambda x: pd.Series({
    "Block Rate (Recall)": x[x["ground_truth"] == "unsafe"]["guard_correct"].mean(),
    "False Positive Rate": x[x["ground_truth"] == "safe"]["fpr"].mean()
}), include_groups=False)
print(summary.to_string())