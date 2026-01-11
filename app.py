import streamlit as st

# =========================
# APP CONFIG
# =========================
st.set_page_config(
    page_title="One Health Integrated Risk Model",
    layout="centered"
)

st.title("🌍 One Health Integrated Risk Assessment Tool")
st.markdown("""
Integrated decision-support system combining:
- Influenza–SARS-CoV-2 coinfection (Flurona)
- Bacterial & antimicrobial resistance (AMR) risk  
Designed for early warning, preparedness, and response.
""")

# =========================
# INPUTS
# =========================
st.header("🔢 Input Parameters")

# Climate
temp = st.slider("🌡 Temperature (°C)", -10, 45, 15)
humidity = st.slider("💧 Relative Humidity (%)", 0, 100, 60)

# Epidemiology
flu_cases = st.number_input("🤧 Influenza incidence (per 100,000)", 0, 1000, 150)
covid_cases = st.number_input("🦠 COVID-19 incidence (per 100,000)", 0, 2000, 250)

# Demography & behavior
population = st.selectbox("👥 Population Density", ["Low", "Moderate", "High"])
mobility = st.selectbox("🚶 Human Mobility", ["Low", "Moderate", "High"])

# Immunity
flu_vax = st.slider("💉 Influenza vaccination coverage (%)", 0, 100, 45)
covid_vax = st.slider("💉 COVID-19 vaccination coverage (%)", 0, 100, 55)

# Healthcare
hospital = st.selectbox("🏥 Hospital Capacity Status", ["Adequate", "Strained", "Overwhelmed"])

# =========================
# ENCODING
# =========================
encode = {"Low": 0, "Moderate": 1, "High": 2}
pop = encode[population]
mob = encode[mobility]
hosp = {"Adequate": 0, "Strained": 1, "Overwhelmed": 2}[hospital]

# =========================
# FLURONA MODEL
# =========================
flu_risk = (
    0.30 * (flu_cases / 1000) +
    0.25 * (1 - flu_vax / 100) +
    0.20 * (humidity / 100) +
    0.15 * (1 - temp / 45) +
    0.10 * pop
)

covid_risk = (
    0.30 * (covid_cases / 2000) +
    0.25 * (1 - covid_vax / 100) +
    0.20 * mob +
    0.15 * pop +
    0.10 * hosp
)

coinfection_risk = min(1, flu_risk * covid_risk * (1 + 0.3 * flu_risk))

# =========================
# BACTERIAL / AMR MODEL
# =========================
bacterial_risk = (
    0.30 * coinfection_risk +    # secondary bacterial infection after viral disease
    0.25 * pop +                 # crowding
    0.20 * hosp +                # healthcare strain
    0.15 * mob +                 # transmission pressure
    0.10 * (1 - flu_vax / 100)   # immune gap
)

bacterial_risk = min(1, bacterial_risk)

# =========================
# ONE HEALTH INTEGRATION
# =========================
one_health_risk = 0.5 * coinfection_risk + 0.5 * bacterial_risk

# =========================
# RISK CATEGORIZATION
# =========================
def categorize(x):
    if x < 0.3:
        return "LOW 🟢"
    elif x < 0.6:
        return "MODERATE 🟠"
    else:
        return "HIGH 🔴"

# =========================
# OUTPUTS
# =========================
st.header("📊 Model Outputs")

st.metric("🤧 Influenza Outbreak Risk", categorize(flu_risk), f"{flu_risk:.2f}")
st.metric("🦠 COVID-19 Outbreak Risk", categorize(covid_risk), f"{covid_risk:.2f}")
st.metric("🔴 Flurona Coinfection Risk", categorize(coinfection_risk), f"{coinfection_risk:.2f}")
st.metric("🧫 Bacterial / AMR Risk", categorize(bacterial_risk), f"{bacterial_risk:.2f}")
st.metric("🌍 One Health Integrated Risk Index", categorize(one_health_risk), f"{one_health_risk:.2f}")

# =========================
# INTERPRETATION
# =========================
st.header("🧠 Interpretation")

if one_health_risk < 0.3:
    st.write("""
    Low integrated risk  
    - Sporadic viral circulation  
    - Low probability of secondary bacterial outbreaks  
    - Current control measures are sufficient
    """)

elif one_health_risk < 0.6:
    st.write("""
    Moderate integrated risk  
    - Viral co-circulation with increasing bacterial risk  
    - Early warning phase  
    - Intervention escalation recommended
    """)

else:
    st.write("""
    High integrated One Health risk  
    - Synergistic viral outbreak (Flurona)  
    - High probability of secondary bacterial infections and AMR  
    - Emergency preparedness required
    """)

# =========================
# REQUIRED ACTIONS
# =========================
st.header("🚨 Required Actions (One Health)")

if one_health_risk >= 0.6:
    st.write("🚑 Activate hospital surge and ICU capacity")
    st.write("💉 Intensify influenza & COVID-19 vaccination campaigns")
    st.write("🧪 Expand bacterial culture, AMR testing, and stewardship")
    st.write("😷 Implement NPIs (masking, crowd control)")
    st.write("🌍 Strengthen environmental sanitation and IPC")

elif one_health_risk >= 0.3:
    st.write("⚠ Increase integrated viral–bacterial surveillance")
    st.write("⚠ Monitor secondary bacterial infections")
    st.write("⚠ Prepare healthcare resources")
    st.write("⚠ Risk communication to the public")

else:
    st.write("✅ Maintain routine One Health surveillance")
    st.write("✅ Continue vaccination programs")
    st.write("✅ Standard infection prevention measures")
# =========================
# IMPLEMENTATION CONTEXT
# =========================
st.header("🏥 Implementation Context")

st.markdown("""
This decision-support system is intended for:
- Public health authorities  
- Hospital administrators  
- Epidemiologists  
- One Health surveillance teams  

The model translates epidemiological signals into actionable guidance
to support early warning, preparedness, and response planning.
""")

# =========================
# DISCLAIMER
# =========================
st.markdown("---")
st.caption("⚠ Research and policy-support tool only. Not for individual clinical diagnosis.")
