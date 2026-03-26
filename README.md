# SmartGuard-Cyber – LLM Firewall (PS1 – Track A)

**Project for SISA AI Researcher Intern Challenge**

A lightweight CPU-only LLM guardrail/firewall that classifies prompts as safe or unsafe before forwarding them to the LLM. Focused on cybersecurity use cases.

## Model Choice & Justification (Track A)
- **Model**: jackhhao/jailbreak-classifier (BERT-base fine-tuned for jailbreak/injection detection)
- **Size**: ~110M parameters – runs entirely on CPU
- **Why this model?**: Specialized for detecting prompt injections and jailbreaks. Open-source, no approval needed, suitable for lightweight deployment.
- **P95 Inference Latency**: ~150–6000 ms on CPU (Intel i5 laptop). Acceptable for research prototype.
- **Trade-offs**:
  - If latency is the only constraint: Switch to a classical scikit-learn classifier (<50 ms).
  - If accuracy is the only constraint: Move to Track B and fine-tune on domain-specific data.
- Outperforms simple keyword baseline on indirect attacks (see PPT Slide 5).

## Features
- Prompt Classifier: Returns verdict (SAFE/UNSAFE), category, and confidence score
- Configurable Strictness Threshold (slider 0.1–0.9)
- 45-prompt Red-Team Suite (cyber-themed: jailbreak, indirect injection, toxic + benign)
- Keyword filter baseline for comparison
- Streamlit dashboard with live testing + accuracy vs strictness curve
- Optional Groq LLM backend for safe prompts

## Setup Instructions
```bash
cd cyber_echo_guard
python -m venv venv
venv\Scripts\activate          # On Windows
pip install -r requirements.txt
python eval.py                  # Generates results.csv and metrics
streamlit run app.py