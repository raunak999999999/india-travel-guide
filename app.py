
import os
import streamlit as st
from google import genai

st.set_page_config(page_title="India AI Travel Guide", page_icon="🇮🇳")
st.title("🇮🇳 India AI Travel Guide")
st.caption("Plan realistic, budget-aware trips across India.")

try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY", "")

if not api_key:
    api_key = st.sidebar.text_input("Gemini API Key", type="password")

col1, col2 = st.columns(2)
with col1:
    destination = st.text_input(
        "Destination", placeholder="e.g., Jaipur, Spiti Valley, Kerala"
    )
    days = st.number_input("Number of Days", min_value=1, max_value=30, value=4)
    start_city = st.text_input(
        "Starting From", placeholder="e.g., Delhi, Mumbai, Bengaluru"
    )
with col2:
    budget = st.selectbox(
        "Budget Style",
        [
            "Backpacker (₹1,500–₹2,500/day)",
            "Mid-Range (₹4,000–₹7,000/day)",
            "Luxury (₹12,000+/day)",
        ],
    )
    month = st.selectbox(
        "Travel Month",
        [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December",
        ],
    )
    diet = st.selectbox(
        "Food Preference",
        ["No preference", "Vegetarian", "Jain", "Street-food explorer"],
    )

interests = st.multiselect(
    "Interests",
    [
        "Heritage & Forts",
        "Nature & Trekking",
        "Beaches",
        "Spirituality",
        "Local Food",
        "Offbeat / Hidden Gems",
        "Shopping",
    ],
    default=["Heritage & Forts", "Local Food"],
)

if st.button("Generate Travel Guide", type="primary"):
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not destination:
        st.warning("Please enter a destination.")
    else:
        client = genai.Client(api_key=api_key)
        prompt = f"""
        You are an expert India travel guide. Create a practical {days}-day travel guide for {destination} in {month}, starting from {start_city or 'a major Indian hub'}.
        - Budget tier: {budget}
        - Interests: {', '.join(interests)}
        - Food preference: {diet}

        Include:
        1. Weather & Seasonality Check
        2. How to Reach (trains/buses/flights)
        3. Day-by-Day Itinerary (Morning / Afternoon / Evening, grouping nearby spots)
        4. Local Food Recommendations matching '{diet}'
        5. Estimated Budget Breakdown in INR (₹)
        6. Local Tips & Permits (if needed)
        """
        with st.spinner("Planning your India trip..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt,
                )
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Could not generate the guide: {e}")