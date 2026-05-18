import streamlit as st
from google import genai
from google.genai import types

# ----------------------------------------------------
# 1. API CONFIGURATION & INITIALIZATION
# ----------------------------------------------------
# Yahan apni asli Gemini API key enter karen
GEMINI_API_KEY = streamlit run app.py
def get_gemini_client():
    try:
        # Naya google-genai SDK client initialize kar raha hai
        return genai.Client(api_key=GEMINI_API_KEY)
    except Exception as e:
        st.error(f"Client Initialization Error: {e}")
        return None

client = get_gemini_client()

# ----------------------------------------------------
# 2. FRONTEND CONFIGURATION (Streamlit Page Setup)
# ----------------------------------------------------
st.set_page_config(
    page_title="AI Blood Bank Assistant",
    page_icon="🩸",
    layout="wide"
)

# App Title & Styling
st.markdown("<h1 style='text-align: center; color: #d9534f;'>🩸 AI Blood Bank & Donor Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Your intelligent companion for blood compatibility, donor eligibility, and emergency queries.</p>", unsafe_allow_html=True)
st.write("---")

# Layout: Creating Tabs for Different Features
tab1, tab2, tab3 = st.tabs(["🤖 AI Smart Assistant", "📊 Quick Compatibility Chart", "📋 Donor Eligibility Guidelines"])

# ----------------------------------------------------
# TAB 1: BACKEND + FRONTEND FOR AI CHAT
# ----------------------------------------------------
with tab1:
    st.subheader("Ask the AI Assistant")
    st.caption("Example: 'Can an O-ve person give blood to an AB+ve person?' or 'I am taking antibiotics, can I donate blood?'")
    
    user_query = st.text_input("Enter your question regarding blood donation or availability:", placeholder="Type here...")
    
    if st.button("Ask Assistant", type="primary"):
        if not user_query:
            st.warning("Please enter a question first!")
        elif GEMINI_API_KEY == "YOUR_GEMINI_API_KEY_HERE":
            st.error("Please replace 'YOUR_GEMINI_API_KEY_HERE' with your actual Gemini API Key in the code.")
        else:
            with st.spinner("AI is analyzing your query..."):
                try:
                    # AI Core System Instructions for Medical Guardrails
                    system_instruction = (
                        "You are an expert AI Blood Bank Assistant. Provide accurate, helpful, "
                        "and medically sound information regarding blood donation, blood types, compatibility, "
                        "and urgency. Always include a short disclaimer that medical emergencies should "
                        "be verified with a doctor or certified blood bank."
                    )
                    
                    # API Call using the modern SDK
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=user_query,
                        config=types.GenerateContentConfig(
                            system_instruction=system_instruction,
                            temperature=0.3, # Lower temperature for more factual responses
                        )
                    )
                    
                    # Displaying Output
                    st.success("Response Generated:")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"An error occurred while fetching the response: {e}")

# ----------------------------------------------------
# TAB 2: FRONTEND UI FOR COMPATIBILITY CHART
# ----------------------------------------------------
with tab2:
    st.subheader("Blood Group Compatibility Matrix")
    st.write("Quick reference for who can give/receive blood:")
    
    # Static Data representation for user ease
    compatibility_data = {
        "Blood Type": ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
        "Can Give Blood To": ["A+, AB+", "A+, A-, AB+, AB-", "B+, AB+", "B+, B-, AB+, AB-", "AB+", "AB+, AB-", "A+, B+, AB+, O+", "Everyone (Universal Donor)"],
        "Can Receive Blood From": ["A+, A-, O+, O-", "A-, O-", "B+, B-, O+, O-", "B-, O-", "Everyone (Universal Recipient)", "A-, B-, AB-, O-", "O+, O-", "O-"]
    }
    st.table(compatibility_data)

# ----------------------------------------------------
# TAB 3: DONOR ELIGIBILITY (static info)
# ----------------------------------------------------
with tab3:
    st.subheader("Standard Donor Screening Checklist")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### ✅ You CAN Donate If:
        * You are between **17 - 65 years** old.
        * Your weight is at least **50 kg**.
        * Your hemoglobin level is sufficient.
        * You feel healthy and do not have a fever/flu today.
        """)
        
    with col2:
        st.markdown("""
        ### ❌ You CANNOT Donate If:
        * You are pregnant or breastfeeding.
        * You got a tattoo or piercing in the last 6 months.
        * You have a major viral infection (Hepatitis, HIV, etc.).
        * You took certain antibiotics within the last 48 hours.
        """)

# Footer
st.write("---")
st.markdown("<p style='text-align: center; color: gray;'>AI Blood Bank Assistant - For Educational & Informational Purposes Only.</p>", unsafe_allow_html=True)