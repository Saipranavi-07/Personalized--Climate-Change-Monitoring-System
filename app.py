import streamlit as st
import requests
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

st.set_page_config(layout="centered")

# -----------------------------
# UI STYLE
# -----------------------------
st.markdown("""
<style>
.block-container {
    max-width: 500px;
    margin: auto;
}
h1 {
    text-align:center;
}
.card {
    background:#111827;
    padding:20px;
    border-radius:15px;
}
.result {
    padding:25px;
    border-radius:20px;
    font-size:18px;
}
.low {background:#065f46;}
.medium {background:#92400e;}
.high {background:#7f1d1d;}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# INDIA CITIES
# -----------------------------
cities = [
"Delhi","Mumbai","Bangalore","Hyderabad","Chennai","Kolkata","Pune","Ahmedabad",
"Jaipur","Lucknow","Kanpur","Nagpur","Indore","Bhopal","Patna","Surat",
"Vadodara","Rajkot","Visakhapatnam","Vijayawada","Guntur","Tirupati",
"Coimbatore","Madurai","Mysore","Chandigarh","Amritsar","Ludhiana",
"Agra","Varanasi","Meerut","Ranchi","Raipur","Goa","Shimla","Dehradun",
"Srinagar","Jammu","Kochi","Trivandrum","Mangalore"
]

# -----------------------------
# WEATHER FUNCTION
# -----------------------------
def get_temperature(city):
    try:
        geo = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}")
        data = geo.json()

        lat = data["results"][0]["latitude"]
        lon = data["results"][0]["longitude"]

        weather = requests.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        )

        return weather.json()["current_weather"]["temperature"]
    except:
        return None

# -----------------------------
# ✅ UPDATED TITLE
# -----------------------------
st.markdown("<h1>🌍 PERSONALIZED CLIMATE CHANGE IMPACT MONITORING SYSTEM</h1>", unsafe_allow_html=True)

# -----------------------------
# INPUT UI
# -----------------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

city = st.selectbox("Select Your City", cities)

occupation = st.selectbox("Occupation", [
    "Student","Farmer","Office Worker","Outdoor Worker",
    "Driver","Teacher","Doctor","Engineer"
])

age = st.number_input("Enter Age", 1, 100)

health = st.selectbox("Health Condition", [
    "None","Asthma","Heart Disease","Respiratory Issues",
    "Diabetes","BP","Allergies","Obesity",
    "Kidney Disease","Lung Infection","Weak Immunity"
])

analyze = st.button("🚀 Analyze Impact")

st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# RESULT
# -----------------------------
if analyze:

    temp = get_temperature(city)

    if temp is None:
        st.error("❌ Invalid city or weather unavailable")
        st.stop()

    # WEATHER TYPE
    if temp > 35:
        weather = "Hot"
    elif temp < 15:
        weather = "Cold"
    else:
        weather = "Moderate"

    # RISK SCORE
    score = 50
    if weather == "Hot":
        score += 20
    if occupation == "Outdoor Worker":
        score += 10
    if health != "None":
        score += 10

    # RISK LEVEL
    if score < 60:
        color = "low"
        risk = "Low Risk"
    elif score < 80:
        color = "medium"
        risk = "Moderate Risk"
    else:
        color = "high"
        risk = "High Risk"

    # PRECAUTIONS
    precautions = [
        "Stay hydrated",
        "Avoid extreme weather",
        "Maintain healthy routine"
    ]

    if score > 70:
        precautions.append("Avoid outdoor exposure")

    # DISPLAY
    st.markdown(f'<div class="result {color}">', unsafe_allow_html=True)

    st.markdown("## 📊 Climate Analysis")
    st.write(f"📍 City: {city}")
    st.write(f"🌡 Temperature: {temp}°C")
    st.write(f"🎯 Risk Score: {score}/100")
    st.write(f"⚠️ {risk}")

    st.markdown("### 🛡 Precautions")
    for p in precautions:
        st.write(f"• {p}")

    # -----------------------------
    # PDF GENERATION
    # -----------------------------
    def generate_pdf():
        file = "report.pdf"
        doc = SimpleDocTemplate(file)
        styles = getSampleStyleSheet()

        title = ParagraphStyle(name="Title", fontSize=18, alignment=1)
        section = ParagraphStyle(
            name="Section",
            fontSize=14,
            textColor=colors.white,
            backColor=colors.darkblue,
            alignment=1,
            spaceAfter=10,
            leading=18
        )

        content = []

        content.append(Paragraph("Climate Impact Report", title))
        content.append(Spacer(1, 15))

        data = [
            ["City", city],
            ["Temperature", f"{temp} °C"],
            ["Occupation", occupation],
            ["Age", str(age)],
            ["Health", health],
            ["Risk Score", f"{score}/100"],
            ["Risk Level", risk]
        ]

        table = Table(data)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (0,-1), colors.lightgrey),
            ("GRID", (0,0), (-1,-1), 1, colors.black)
        ]))

        content.append(table)
        content.append(Spacer(1, 20))

        content.append(Paragraph("PRECAUTIONS", section))

        for p in precautions:
            content.append(Paragraph(f"• {p}", styles["Normal"]))

        doc.build(content)
        return file

    pdf = generate_pdf()

    with open(pdf, "rb") as f:
        st.download_button(
            "📄 Download Report",
            data=f.read(),
            file_name="Climate_Report.pdf",
            mime="application/pdf"
        )

    st.markdown('</div>', unsafe_allow_html=True)