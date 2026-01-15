# 💰 FinCheck AI: Automated Financial Auditor

### 🎯 Project Overview
**FinCheck AI** is an intelligent financial analysis tool designed to democratize access to high-level financial auditing for SMEs and junior accountants. Aligned with **SDG 8 (Decent Work & Economic Growth)**, it helps businesses understand their financial health instantly.

Using **Google's Gemini 2.5 Flash** model, the tool parses PDF financial statements (Balance Sheets/P&L), calculates key ratios (Liquidity, Solvency, Profitability), and generates a strategic audit report with actionable advice.

### ✨ Key Features
* **📄 PDF Statement Parsing:** Extracts complex financial data from unstructured PDF documents.
* **🤖 CFO Agent:** Acts as an automated Chief Financial Officer to detect risks (e.g., declining margins, high debt).
* **📊 Visual Health Score:** Calculates a 0-100 "Financial Health Score" visualized with Plotly gauge charts.
* **🚩 Risk Detection:** Automatically flags red flags like "Liquidity Crises" or "Unrecognized Liabilities."

### 🛠️ Tech Stack
* **Language:** Python 3.12
* **Frontend:** Streamlit
* **AI Model:** Google Gemini 2.5 Flash (Generative AI)
* **Visualization:** Plotly Graph Objects
* **Data Processing:** PyPDF2, JSON

### ⚙️ How to Run
1.  **Clone the repository.**
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Get a Gemini API Key** from Google AI Studio.
4.  **Run the app:**
    ```bash
    streamlit run app.py
    ```

---
*Developed by Mangesh Singh Chauhan for the IBM SkillsBuild Applied AI Challenge.*