import streamlit as st
import google.generativeai as genai
import PyPDF2 as pdf
import json
import plotly.graph_objects as go

# Page Configuration
st.set_page_config(page_title="FinCheck AI", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #2E8B57; color: white; }
    </style>
    """, unsafe_allow_html=True)

# Header
st.title("💰 FinCheck AI: Automated Financial Analyst")
st.markdown("### SDG 8: Economic Growth & Financial Health")

# Sidebar
with st.sidebar:
    st.header("🔑 Authentication")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    if api_key:
        genai.configure(api_key=api_key)
        st.success("CFO Agent Ready")
    
    st.markdown("---")
    st.info("💡 **Tip:** Upload a Balance Sheet or Income Statement (PDF) for instant ratio analysis.")

# Main Inputs
st.subheader("1️⃣ Upload Financial Statement")
uploaded_file = st.file_uploader("Upload PDF (Balance Sheet/P&L)", type="pdf")

# PDF Extraction Function
def input_pdf_text(uploaded_file):
    reader = pdf.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# The Analysis Button
if st.button("Generate Audit Report"):
    if not api_key:
        st.error("⚠️ Please enter your API Key in the sidebar.")
    elif not uploaded_file:
        st.error("⚠️ Please upload a Financial Document.")
    else:
        with st.spinner("📊 Analyzing financial health..."):
            try:
                # 1. Read PDF
                text = input_pdf_text(uploaded_file)
                
                # 2. The CFO Prompt
                input_prompt = f"""
                Act as an expert Chief Financial Officer (CFO) and Senior Financial Analyst.
                Analyze the following financial document text.

                DOCUMENT TEXT: {text}

                Your goal is to extract key financial data and perform a ratio analysis.
                Output purely valid JSON with the following structure:
                {{
                    "Company_Health_Score": "number between 0 and 100 (integer)",
                    "Key_Ratios": {{
                        "Net_Profit_Margin": "percentage string or 'N/A'",
                        "Current_Ratio": "number string or 'N/A'",
                        "Debt_to_Equity": "number string or 'N/A'"
                    }},
                    "Executive_Summary": "2 sentences summarizing the financial status.",
                    "Red_Flags": ["Risk 1", "Risk 2"],
                    "Strategic_Advice": ["Advice 1", "Advice 2"]
                }}
                If specific numbers are missing, estimate based on context or state 'N/A'. Be strict about financial health.
                """
                
                # 3. Call Gemini
                model = genai.GenerativeModel('gemini-2.5-flash') 
                response = model.generate_content(input_prompt)
                
                # 4. Parse JSON
                response_text = response.text.replace("```json", "").replace("```", "").strip()
                data = json.loads(response_text)
                
                # 5. Display Results
                st.markdown("---")
                st.header("📑 Financial Health Report")
                
                # Health Score Gauge
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    score = int(data['Company_Health_Score'])
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number",
                        value = score,
                        title = {'text': "Health Score"},
                        gauge = {
                            'axis': {'range': [0, 100]},
                            'bar': {'color': "#2E8B57"},
                            'steps' : [
                                {'range': [0, 50], 'color': "#ffebee"},
                                {'range': [50, 75], 'color': "#fff3e0"},
                                {'range': [75, 100], 'color': "#e8f5e9"}
                            ],
                        }
                    ))
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    st.subheader("📋 Executive Summary")
                    st.info(data['Executive_Summary'])
                    
                    st.subheader("🔢 Key Ratios Detected")
                    ratios = data['Key_Ratios']
                    c1, c2, c3 = st.columns(3)
                    c1.metric("Profit Margin", ratios['Net_Profit_Margin'])
                    c2.metric("Current Ratio", ratios['Current_Ratio'])
                    c3.metric("Debt/Equity", ratios['Debt_to_Equity'])

                # Risks and Advice
                col3, col4 = st.columns(2)
                with col3:
                    st.subheader("🚩 Red Flags / Risks")
                    for flag in data['Red_Flags']:
                        st.error(f"• {flag}")
                
                with col4:
                    st.subheader("💡 Strategic Advice")
                    for tip in data['Strategic_Advice']:
                        st.success(f"• {tip}")

            except Exception as e:
                st.error(f"Error: {e}")
