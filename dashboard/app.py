import streamlit as st
import pandas as pd

# # 1. Page Config
st.set_page_config(page_title="Student Performance")
st.title("🎓 Student Performance Analysis")

# # 2. Data loading function
@st.cache_data
def load_data():
    # Data load karna
    df = pd.read_csv("data/cleaned_students.csv") # Aapki csv file ka path
    
    # 'total_score' ka use karke average nikalna
    df['average_score'] = df['total_score'] / 3
    
    # 'status' column banayein (At-Risk check karne ke liye)
    df['status'] = df['average_score'].apply(lambda x: 'At-Risk' if x < 60 else 'Normal')
    
    return df

# # 3. Data load call
df = load_data()

# # 4. Dashboard display
st.write("### Data Overview")
# --- Sidebar Filters ---
st.sidebar.header("Dashboard Filters")

# # 1. Gender Filter
gender_list = ["All"] + list(df["gender"].unique())
selected_gender = st.sidebar.selectbox("Select Gender", gender_list)

# # 2. Race/Ethnicity Filter
race_list = ["All"] + list(df["race/ethnicity"].unique())
selected_race = st.sidebar.selectbox("Select Race/Ethnicity", race_list)
# --- Data Filtering Logic ---
filtered_df = df.copy()

if selected_gender != "All":
    filtered_df = filtered_df[filtered_df["gender"] == selected_gender]

if selected_race != "All":
    filtered_df = filtered_df[filtered_df["race/ethnicity"] == selected_race]


st.write("### Filtered Data Overview")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Students", len(filtered_df))

with col2:
    st.metric(
        "Average Marks",
        f"{filtered_df['math score'].mean():.2f}"
    )

st.subheader("At-Risk Analysis")

at_risk_count = len(filtered_df[ filtered_df['status'] == 'At-Risk'])  


st.metric("Total At-Risk Students", at_risk_count)

# Student Details table
st.subheader("Student Details")
st.dataframe(filtered_df, use_container_width=True)


st.subheader("Math Score Distribution")

# Streamlit ka built-in bar_chart 
st.bar_chart(filtered_df["math score"].value_counts().sort_index())



st.subheader("Correlation: Test Prep vs Math score")


st.line_chart(filtered_df.groupby('test preparation course')['math score'].mean())

