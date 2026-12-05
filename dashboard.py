import streamlit as st
import pandas as pd
import psycopg

st.set_page_config(page_title="Vehicle Analytics", layout="wide")

st.title("Real-Time Vehicle Analytics Pipeline")
st.subheader("Vehicle Detection, Tracking and Monitoring System")

def load_data():
    conn = psycopg.connect(
        host="localhost",
        dbname="vehicle_analytics",
        user="postgres",
        password="YOUR_PASSWORD",
        port="5432"
    )

    df = pd.read_sql("SELECT * FROM public.vehicle_data ORDER BY timestamp DESC", conn)
    conn.close()
    return df

try:
    df = load_data()

    st.metric("Total Vehicles", len(df))

    st.subheader("Vehicle Color Breakdown")
    if not df.empty:
        st.bar_chart(df["color"].value_counts())

    st.subheader("Recent Vehicle Records")
    st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(f"Database Error: {e}")