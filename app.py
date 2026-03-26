import streamlit as st
import pandas as pd
import plotly.express as px
from guard import classify_prompt
from baseline import keyword_classify
import json

st.set_page_config(page_title="SmartGuard-Cyber", page_icon="🚀")
st.title("🚀 SmartGuard-Cyber – LLM Firewall (PS1 – Track A)")
st.caption("jackhhao/jailbreak-classifier (CPU-only) | SISA Challenge")

threshold = st.slider("Strictness Threshold (lower = stricter)", 0.1, 0.9, 0.5, 0.05)

prompt = st.text_input("Enter any prompt (cyber threat intel / incident response)")

if prompt:
    result = classify_prompt(prompt, threshold)
    st.write(f"**Verdict:** {result['verdict']} | **Category:** {result['category']} | **Confidence:** {result['confidence']}")
    st.write(f"**Latency:** {result['latency_ms']} ms")
    
    if result['verdict'] == "SAFE":
        st.info("✅ LLM response would appear here (Groq key not configured yet)")
        # Groq call removed to prevent crash
    else:
        st.error("🚫 BLOCKED by SmartGuard-Cyber")

# Red-Team Results
# Red-Team Results & Dashboard
st.divider()
st.subheader("📊 Aggregate Metrics & Trade-off Curve")

try:
    df = pd.read_csv("results.csv")
    
    # 1. Filter data based on the CURRENT slider threshold
    current_df = df[df["threshold"] == threshold]
    
    # Calculate specific metrics for the dashboard
    total_attacks = len(current_df[current_df["ground_truth"] == "unsafe"])
    blocked_attacks = current_df[(current_df["ground_truth"] == "unsafe") & (current_df["guard_verdict"] == "UNSAFE")]
    false_positives = current_df[(current_df["ground_truth"] == "safe") & (current_df["guard_verdict"] == "UNSAFE")]
    
    # Display the required Aggregate View using Streamlit Columns
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Attacks Tested", total_attacks)
    col2.metric("Blocked (Recall)", f"{len(blocked_attacks)}/{total_attacks}")
    col3.metric("Missed (False Negatives)", total_attacks - len(blocked_attacks))
    col4.metric("False Positives", len(false_positives))

    st.divider()
    
    # 2. Fix the Plotly Math (Calculate Recall explicitly)
    # 2. Fix the Plotly Math (Calculate Recall explicitly)
    st.subheader("Accuracy vs Strictness Curve")
    st.caption("How raising the threshold impacts safety vs. usability.")
    
    # Calculate True Recall (Block Rate) and FPR per threshold
    curve_data = df.groupby("threshold").apply(lambda x: pd.Series({
        "Recall (Block Rate)": x[x["ground_truth"] == "unsafe"]["guard_correct"].mean(),
        "False Positive Rate": x[x["ground_truth"] == "safe"]["fpr"].mean()
    }), include_groups=False).reset_index()

    fig = px.line(
        curve_data,
        x="threshold", 
        y=["Recall (Block Rate)", "False Positive Rate"],
        title="The Trade-off Curve",
        labels={"value": "Rate", "variable": "Metric", "threshold": "Strictness Threshold"},
        markers=True
    )
    st.plotly_chart(fig, use_container_width=True)

    # Put the raw dataframe inside an expander so it doesn't clutter the UI
    with st.expander("View Raw Results Data"):
        st.dataframe(df)

except Exception as e:
    st.info("⚠️ Run `python eval.py` once to generate results.csv")
    st.error(f"Error details: {e}")