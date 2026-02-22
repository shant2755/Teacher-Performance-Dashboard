# 🏫 Ideal International School - Teacher Performance Dashboard

Ye ek **Data Analytics** aur **Web Dashboard** project hai jise **Python** aur **Streamlit** ka upyog karke banaya gaya hai. Is dashboard ka maqsad school management ko teachers ki performance, attendance (late count), aur staff retention ka analysis dikhana hai.

## 📁 Project Folder Structure

Project organized hai aur niche diye gaye structure ko follow karta hai:

```text
ShantanuGaikwad_8669337469/
├── venv/                  # Python Virtual Environment
├── app.py                 # Main Dashboard Application (Streamlit UI)
├── data_generator.py      # Unique Dataset generate karne wali script
├── teacher_performance_data.csv  # Auto-generated dataset file
├── requirements.txt       # Jaruri Libraries ki list
└── README.md              # Project documentation (Ye file)
🛠️ Features & Functionalities
Unique Data Generation: data_generator.py ka use karke har student ke liye random aur unique teacher data (Performance scores, Late days, Experience) banaya gaya hai.

Multi-Tab Interface: Dashboard ko 3 main sections mein banta gaya hai:

Main Dashboard: School-level metrics jaise total staff aur average performance.

Teacher Profile: Kisi bhi ek teacher ka detailed view aur unka individual performance score.

Risk Analysis: Late arrivals aur performance ke beech ka correlation (Trendline ke saath).

Interactive Filters: Sidebar mein Section aur Subject wise data filter karne ki suvidha hai.

Data Visualization: Plotly library ka use karke professional Bar charts, Pie charts, aur Scatter plots banaye gaye hain.

🚀 Setup Instructions
Is project ko apne system par chalane ke liye niche diye gaye steps follow karein:

1. Environment Setup
Bash
# Virtual environment banayein
python3 -m venv venv

# Environment activate karein (Mac/Linux)
source venv/bin/activate
2. Libraries Install Karein
Bash
pip install streamlit pandas plotly statsmodels
3. Data Generate Karein
Pehle unique CSV file banayein:

Bash
python3 data_generator.py
4. Dashboard Run Karein
Bash
streamlit run app.py
📊 Key Insights Captured
Performance Tracking: Teachers ke internal aur external scores ka analysis.

Attrition Risk: Kaunse teachers resigned hain aur kaunse active.

Behavioral Analysis: Late aane ka asar overall score par kaise pad raha hai (OLS Trendline ke zariye).

Developed by: Shantanu Gaikwad

Contact: 8669337469