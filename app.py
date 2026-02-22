import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. Page Config & Professional Theme
st.set_page_config(page_title="Ideal International Dashboard", layout="wide")

st.markdown("""
    <style>
    .stApp { background-color: #0b0e14; color: #ffffff; }
    div[data-testid="metric-container"] { 
        background-color: #161b22; 
        border: 1px solid #30363d; 
        padding: 15px; 
        border-radius: 10px; 
    }
    </style>
    """, unsafe_allow_html=True)

# 2. Data Loading
@st.cache_data
def load_data():
    return pd.read_csv("teacher_performance_data.csv")

try:
    df = load_data()
except:
    st.error("teacher_performance_data.csv nahi mili! Pehle data_generator.py run karein.")
    st.stop()

# 3. Sidebar Filters
st.sidebar.title("🏫 Admin Panel")
st.sidebar.subheader("Filters")
sec_filter = st.sidebar.multiselect("Select Section", df['Section'].unique(), default=df['Section'].unique())
sub_filter = st.sidebar.multiselect("Select Subject", df['Subject'].unique(), default=df['Subject'].unique())

filtered_df = df[(df['Section'].isin(sec_filter)) & (df['Subject'].isin(sub_filter))]

# 4. Main Tabs
tab1, tab2, tab3 = st.tabs(["📊 Main Dashboard", "👨‍🏫 Teacher Profile", "📉 Attrition & Late Count"])

# --- TAB 1: DASHBOARD ---
with tab1:
    st.title("Institution Performance Overview")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Staff", len(filtered_df))
    m2.metric("Avg Score", f"{filtered_df['Internal_Score'].mean():.1f}%")
    m3.metric("Late Incidents", filtered_df['Late_Days'].sum())
    m4.metric("Active Teachers", len(filtered_df[filtered_df['Status']=='Active']))

    c1, c2 = st.columns(2)
    with c1:
        fig_bar = px.bar(filtered_df, x="Subject", y="Internal_Score", color="Section", 
                         title="Score by Subject & Section", template="plotly_dark")
        st.plotly_chart(fig_bar, use_container_width=True)
    with c2:
        fig_pie = px.pie(filtered_df, names="Status", hole=0.4, title="Staff Retention Status", 
                         color_discrete_sequence=px.colors.sequential.RdBu)
        st.plotly_chart(fig_pie, use_container_width=True)

# --- TAB 2: TEACHER PROFILE ---
with tab2:
    st.title("Individual Teacher Analysis")
    selected_teacher = st.selectbox("Choose a Teacher", filtered_df['Name'].unique())
    t_row = filtered_df[filtered_df['Name'] == selected_teacher].iloc[0]

    col_a, col_b = st.columns([1, 2])
    with col_a:
        st.image(f"https://ui-avatars.com/api/?name={selected_teacher.replace(' ', '+')}&size=200&background=random")
        st.write(f"**ID:** {t_row['TeacherID']}")
        st.write(f"**Experience:** {t_row['Experience_Yrs']} Years")
    with col_b:
        st.subheader("Performance Score")
        st.progress(t_row['Internal_Score']/100)
        st.write(f"Internal: {t_row['Internal_Score']}% | External: {t_row['External_Score']}%")
        st.info(f"Attendance Note: Total {t_row['Late_Days']} late arrivals recorded.")

# --- TAB 3: LATE COUNT & ATTRITION ---
with tab3:
    st.title("Risk & Attendance Analysis")
    st.markdown("Is graph se pata chalta hai ki Late aane ka Performance par kya asar pad raha hai.")
    fig_scatter = px.scatter(filtered_df, x="Late_Days", y="Internal_Score", color="Status", 
                             size="Experience_Yrs", hover_name="Name", template="plotly_dark",
                             trendline="ols")
    st.plotly_chart(fig_scatter, use_container_width=True)