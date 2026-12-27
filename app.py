import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="CogniStream Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CogniStream")
st.subheader("Developer Flow-State & Cognitive Load Analytics")

DATA_FILE = Path("data/processed/developer_activity_cleaned.csv")

if not DATA_FILE.exists():
    st.error("Cleaned dataset not found.")
    st.info(
        "Run the data cleaning module first to generate "
        "data/processed/developer_activity_cleaned.csv"
    )
    st.stop()

df = pd.read_csv(DATA_FILE)

required_columns = [
    "Developer_ID",
    "Work_Date",
    "Work_Duration",
    "Break_Duration",
    "Task_Count",
    "Focus_Session",
    "Distraction_Count",
    "Workload_Level",
    "Productivity_Score"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

workload_options = ["All"] + sorted(
    df["Workload_Level"].dropna().unique().tolist()
)

selected_workload = st.sidebar.selectbox(
    "Select Workload Level",
    workload_options
)

if selected_workload != "All":
    df = df[df["Workload_Level"] == selected_workload]

if df.empty:
    st.warning("No records available for this filter.")
    st.stop()

# Key performance indicators
st.markdown("### Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Productivity",
    f"{df['Productivity_Score'].mean():.2f}"
)

col2.metric(
    "Average Work Duration",
    f"{df['Work_Duration'].mean():.2f}"
)

col3.metric(
    "Average Distractions",
    f"{df['Distraction_Count'].mean():.2f}"
)

col4.metric(
    "Total Tasks",
    int(df["Task_Count"].sum())
)

st.divider()

# Workload analysis
st.subheader("Productivity by Workload")

workload_data = (
    df.groupby("Workload_Level")["Productivity_Score"]
    .mean()
    .sort_values(ascending=False)
)

fig1, ax1 = plt.subplots(figsize=(8, 4))
workload_data.plot(kind="bar", ax=ax1)
ax1.set_xlabel("Workload Level")
ax1.set_ylabel("Average Productivity")
ax1.set_title("Workload-wise Productivity")
ax1.tick_params(axis="x", rotation=0)

st.pyplot(fig1)
plt.close(fig1)

# Distraction analysis
st.subheader("Distraction vs Productivity")

fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.scatter(
    df["Distraction_Count"],
    df["Productivity_Score"],
    alpha=0.7
)
ax2.set_xlabel("Distraction Count")
ax2.set_ylabel("Productivity Score")
ax2.set_title("Distraction and Productivity Relationship")

st.pyplot(fig2)
plt.close(fig2)

# Work duration analysis
st.subheader("Work Duration Analysis")

fig3, ax3 = plt.subplots(figsize=(8, 4))
ax3.hist(
    df["Work_Duration"].dropna(),
    bins=10,
    edgecolor="black"
)
ax3.set_xlabel("Work Duration")
ax3.set_ylabel("Number of Records")
ax3.set_title("Work Duration Distribution")

st.pyplot(fig3)
plt.close(fig3)

# Raw dataset
st.subheader("Developer Activity Records")

st.dataframe(df, use_container_width=True)

# Download option
csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv_data,
    file_name="cognistream_filtered_data.csv",
    mime="text/csv"
)

st.success("CogniStream Dashboard loaded successfully!")
