import streamlit as st
import pandas as pd

st.set_page_config(page_title="RegHorizon Forecaster", layout="wide")

# ---------------------------
# Header
# ---------------------------
st.title("🌐 RegHorizon Forecaster")
st.subheader("Navigate regulatory and geopolitical futures in tech & industry")

st.markdown("""
This tool simulates emerging regulatory trends (AI governance, export controls, ESG rules)
and helps you understand risks, opportunities, and ethical implications.
""")

# ---------------------------
# Input Section
# ---------------------------
st.sidebar.header("⚙️ Simulation Controls")

industry = st.sidebar.selectbox(
    "Select Industry",
    ["AI & Software", "Manufacturing", "Semiconductors", "Healthcare Tech", "Finance"]
)

region = st.sidebar.selectbox(
    "Region Focus",
    ["Global", "EU", "USA", "China", "South Asia"]
)

focus_area = st.sidebar.selectbox(
    "Regulatory Focus",
    ["AI Regulation", "Data Privacy", "Export Controls", "ESG Compliance", "Cybersecurity Laws"]
)

risk_level = st.sidebar.slider("Risk Sensitivity", 1, 10, 5)

run = st.sidebar.button("Run Forecast Simulation 🚀")

# ---------------------------
# Core Logic (Simulated Intelligence)
# ---------------------------
def generate_trends(focus):
    trends = {
        "AI Regulation": "Stricter model transparency and auditing requirements emerging globally.",
        "Data Privacy": "Cross-border data transfer restrictions increasing.",
        "Export Controls": "Advanced chip and AI hardware restrictions tightening.",
        "ESG Compliance": "Mandatory sustainability reporting expanding across supply chains.",
        "Cybersecurity Laws": "Incident reporting deadlines becoming shorter and more strict."
    }
    return trends.get(focus, "Regulatory uncertainty increasing across sectors.")

def scenario_simulation(industry, region, focus, risk):
    base_cost = risk * 10

    scenarios = [
        {
            "Scenario": "Strict Regulation",
            "Impact": f"High compliance cost (~${base_cost*3}M) and slower deployment cycles.",
            "Opportunity": "Trust advantage for compliant companies."
        },
        {
            "Scenario": "Balanced Regulation",
            "Impact": f"Moderate cost (~${base_cost*1.5}M) with manageable adaptation.",
            "Opportunity": "Stable innovation environment."
        },
        {
            "Scenario": "Fragmented Global Rules",
            "Impact": "Increased legal complexity across regions.",
            "Opportunity": "Localization service markets grow significantly."
        }
    ]
    return scenarios

def ethical_assessment(focus):
    return [
        "Fairness: Risk of uneven compliance burden on small firms.",
        "Transparency: Demand for explainable AI and audit trails increases.",
        "Accountability: Firms held liable for downstream AI misuse.",
        "Human Impact: Workforce reskilling becomes essential."
    ]

def recommendations():
    return [
        "Build compliance-first architecture (audit logs, traceability).",
        "Invest in regulatory intelligence monitoring systems.",
        "Design modular systems for region-specific adaptation.",
        "Engage early with policymakers and standards bodies.",
        "Integrate ethics review into product lifecycle."
    ]

# ---------------------------
# Output Section
# ---------------------------
if run:
    st.divider()

    st.header("📊 Trend Summary")
    st.info(generate_trends(focus_area))

    st.header("🧪 Scenario Simulations")
    scenarios = scenario_simulation(industry, region, focus_area, risk_level)

    df = pd.DataFrame(scenarios)
    st.dataframe(df, use_container_width=True)

    st.header("⚖️ Ethical Assessment")
    for item in ethical_assessment(focus_area):
        st.write("•", item)

    st.header("🚀 Strategic Recommendations")
    for item in recommendations():
        st.write("•", item)

    st.success("Simulation complete — use insights to guide compliance and strategy planning.")