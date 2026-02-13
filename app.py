
import streamlit as st
from groq import Groq
import pandas as pd
import json
import plotly.express as px

# --- Configuration ---
st.set_page_config(
    page_title="Sales & Marketing GenAI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Groq Client Setup ---
try:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
except Exception as e:
    st.error(f"Error initializing Groq client: {e}. Please check your secrets.toml file.")
    st.stop()

# --- Helper Function for AI Generation ---
def get_ai_response(prompt, model="llama3-70b-8192", temperature=0.7):
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an expert AI assistant for Sales and Marketing. Provide professional, creative, and data-driven insights."},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error generating response: {e}"

# --- UI Styling ---
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #4CAF50;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2196F3;
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        height: 3rem;
        font-size: 1.2rem;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    .stTextArea>div>div>textarea {
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# --- Sidebar Navigation ---
with st.sidebar:
    st.title("🚀 GenAI Toolkit")
    st.markdown("---")
    page = st.radio(
        "Navigate to:",
        ["Campaign Generator", "Sales Pitch Creator", "Lead Scoring", "Market Analysis", "Business Insights"]
    )
    st.markdown("---")
    st.markdown("Powered by **Groq** ⚡")

# --- Page: Campaign Generator ---
if page == "Campaign Generator":
    st.markdown('<div class="main-header">📢 AI Campaign Generator</div>', unsafe_allow_html=True)
    st.markdown("Generate creative marketing campaigns tailored to your product and audience.")
    
    col1, col2 = st.columns(2)
    with col1:
        product_name = st.text_input("Product/Service Name", placeholder="e.g., EcoFriendly Water Bottle")
        target_audience = st.text_input("Target Audience", placeholder="e.g., Environmentally conscious millenials")
    with col2:
        campaign_goal = st.selectbox("Campaign Goal", ["Brand Awareness", "Lead Generation", "Sales Conversion", "Customer Retention"])
        tone = st.select_slider("Tone of Voice", options=["Professional", "Friendly", "Witty", "Urgent", "inspirational"])

    platform = st.multiselect("Platforms", ["Email", "LinkedIn", "Instagram", "Twitter/X", "Facebook"], default=["Email", "LinkedIn"])
    
    if st.button("Generate Campaign"):
        if product_name and target_audience:
            with st.spinner("Brainstorming campaign ideas..."):
                prompt = f"""
                Create a comprehensive marketing campaign for:
                Product: {product_name}
                Target Audience: {target_audience}
                Goal: {campaign_goal}
                Tone: {tone}
                Platforms: {', '.join(platform)}

                Please provide:
                1. A catchy Campaign Title.
                2. Key Messaging Points (3-5 bullet points).
                3. Content ideas for each selected platform.
                4. A suggested call-to-action (CTA).
                """
                response = get_ai_response(prompt)
                st.markdown("### 🎯 Campaign Strategy")
                st.write(response)
        else:
            st.warning("Please fill in the product name and target audience.")

# --- Page: Sales Pitch Creator ---
elif page == "Sales Pitch Creator":
    st.markdown('<div class="main-header">🤝 Sales Pitch Creator</div>', unsafe_allow_html=True)
    st.markdown("Craft persuasive sales pitches for different client personas.")

    col1, col2 = st.columns(2)
    with col1:
        product_offering = st.text_area("Product/Service Description", placeholder="Describe what you are selling...")
    with col2:
        client_persona = st.text_area("Client Persona/Pain Points", placeholder="Describe who you are pitching to and their challenges...")
    
    pitch_length = st.radio("Pitch Length", ["Elevator Pitch (30s)", "Cold Email", "Detailed Proposal"])

    if st.button("Generate Pitch"):
        if product_offering and client_persona:
            with st.spinner("Drafting the perfect pitch..."):
                prompt = f"""
                Write a sales pitch for:
                Product: {product_offering}
                Client Persona: {client_persona}
                Format: {pitch_length}

                The pitch should be persuasive, address the client's pain points directly, and propose a clear solution.
                """
                response = get_ai_response(prompt)
                st.markdown("### 🗣️ Your Sales Pitch")
                st.write(response)
        else:
            st.warning("Please provide product and client details.")

# --- Page: Lead Scoring ---
elif page == "Lead Scoring":
    st.markdown('<div class="main-header">📊 AI Lead Scoring</div>', unsafe_allow_html=True)
    st.markdown("Evaluate lead potential based on key criteria.")

    col1, col2 = st.columns(2)
    with col1:
        budget = st.selectbox("Budget Availability", ["Unknown", "Low (<$1k)", "Medium ($1k-$10k)", "High (>$10k)"])
        timeline = st.selectbox("Purchase Timeline", ["Unknown", "Immediate (<1 month)", "Short term (1-3 months)", "Long term (>3 months)"])
    with col2:
        authority = st.selectbox("Decision Making Authority", ["No", "Influencer", "Decision Maker"])
        need = st.selectbox("Defined Need", ["Unclear", "Vague", "Clear/Urgent"])

    notes = st.text_area("Additional Interactions/Notes", placeholder="E.g., Client was very enthusiastic during the demo...")

    if st.button("Score Lead"):
        with st.spinner("Analyzing lead potential..."):
            prompt = f"""
            Analyze this sales lead and provide a score from 0 to 100 (where 100 is highly likely to convert).
            
            Criteria:
            - Budget: {budget}
            - Timeline: {timeline}
            - Authority: {authority}
            - Need: {need}
            - Notes: {notes}

            Provide:
            1. The Score (0-100).
            2. A brief explanation of the score.
            3. Recommended Next Steps for the sales agent.
            """
            response = get_ai_response(prompt)
            st.markdown("### 🏆 Lead Analysis")
            st.write(response)

# --- Page: Market Analysis ---
elif page == "Market Analysis":
    st.markdown('<div class="main-header">🌍 Market Analysis & Trends</div>', unsafe_allow_html=True)
    st.markdown("Get insights into industry trends and competitive landscape.")

    industry = st.text_input("Industry / Market Niche", placeholder="e.g., Electric Vehicles in Europe")
    competitors = st.text_input("Key Competitors (Optional)", placeholder="e.g., Tesla, VW, BYD")

    analysis_type = st.multiselect("Analysis Components", ["SWOT Analysis", "Market Trends", "Customer Demographics", "Future Outlook"], default=["SWOT Analysis", "Market Trends"])

    if st.button("Analyze Market"):
        if industry:
            with st.spinner("Gathering market intelligence..."):
                prompt = f"""
                Conduct a market analysis for:
                Industry: {industry}
                Competitors: {competitors if competitors else "General market competitors"}
                
                Focus on these aspects: {', '.join(analysis_type)}
                
                Provide a structured report with clear headings.
                """
                response = get_ai_response(prompt)
                st.markdown("### 📈 Market Report")
                st.write(response)
        else:
            st.warning("Please specify an industry.")

# --- Page: Business Insights ---
elif page == "Business Insights":
    st.markdown('<div class="main-header">💡 Strategic Business Insights</div>', unsafe_allow_html=True)
    st.markdown("Upload data or describe a business scenario to get strategic advice.")

    input_method = st.radio("Input Method", ["Text Description", "Upload CSV Data"])

    data_context = ""
    
    if input_method == "Text Description":
        data_context = st.text_area("Describe Business Scenario / Problem", height=150, placeholder="E.g., Our customer retention rate has dropped by 5% this quarter despite new feature launches...")
    else:
        uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.write("Data Preview:", df.head())
            data_summary = df.describe().to_string()
            data_context = f"Here is a summary of the uploaded data:\n{data_summary}\n\nThe user wants insights based on this data."

    if st.button("Generate Insights"):
        if data_context:
            with st.spinner("Analyzing business scenario..."):
                prompt = f"""
                Analyze the following business context and provide strategic insights:
                
                Context:
                {data_context}

                Please provide:
                1. Key Observations.
                2. Potential Causes (if a problem is described).
                3. Actionable Strategic Recommendations.
                """
                response = get_ai_response(prompt)
                st.markdown("### 🧠 Strategic Advice")
                st.write(response)
        else:
            st.warning("Please provide input data or description.")
