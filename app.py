import streamlit as st

# Set page configuration
st.set_page_config(
    page_title="G.O.A.T Car Detailing",
    page_icon="🐐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom Premium Dark Theme CSS
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: #ffffff; }
    h1, h2, h3 { color: #00E676 !important; font-family: 'Helvetica Neue', sans-serif; }
    .stButton>button {
        background-color: #00E676;
        color: #000000;
        font-weight: bold;
        border-radius: 8px;
        width: 100%;
        border: none;
        padding: 0.5rem;
    }
    .stButton>button:hover { background-color: #00c853; color: white; }
    .cta-box {
        background-color: #1f293d;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #00E676;
        text-align: center;
    }
    .phone-link {
        font-size: 24px;
        color: #00E676 !important;
        font-weight: bold;
        text-decoration: none;
    }
    </style>
""", unsafe_allow_html=True)

# Hero Section
st.title("🐐 G.O.A.T Car Detailing")
st.subheader("Phoenix's Elite Mobile Detailers — We Come To You")
st.write("Professional interior & exterior restoration brought directly to your home or office.")

st.markdown("---")

# Service Estimator Tool
st.write("### 🧮 Instant Price Estimator")
st.write("Select your options below to get an instant quote for your vehicle.")

vehicle_type = st.selectbox(
    "Select Vehicle Type:",
    ["Sedan / Coupe", "Compact SUV / Crossover", "Full-Size SUV / Truck / Van"]
)

package = st.selectbox(
    "Select Detailing Package:",
    ["Essential Detail (Maintenance Clean)", "Signature Detail (Deep Refresh & Protect)", "Elite Detail (Full Showroom Restoration)"]
)

# Dynamic pricing logic
base_price = 0
if package.startswith("Essential"):
    base_price = 80
elif package.startswith("Signature"):
    base_price = 150
else:
    base_price = 250

size_addon = 0
if vehicle_type == "Compact SUV / Crossover":
    size_addon = 30
elif vehicle_type == "Full-Size SUV / Truck / Van":
    size_addon = 60

total_estimate = base_price + size_addon

# Display Quote
st.markdown(f"### Estimated Price: **${total_estimate}**")
st.caption("*Final pricing subject to vehicle condition upon arrival.*")

st.markdown("---")

# Features Grid
col1, col2 = st.columns(2)
with col1:
    st.markdown("#### 📍 100% Mobile Service")
    st.write("Operating directly out of Phoenix, AZ 85035. We service the entire West Valley at your convenience.")
with col2:
    st.markdown("#### ✨ Showroom Finish")
    st.write("We use professional-grade ceramic sealants, extraction tools, and premium formulas.")

st.markdown("---")

# Call to Action Container
st.markdown(f"""
    <div class="cta-box">
        <h3>Ready to book your transformation?</h3>
        <p>Tap below to call and lock in your appointment instantly.</p>
        <a class="phone-link" href="tel:+16029050940">📞 (602) 905-0940</a>
    </div>
""", unsafe_allow_html=True)