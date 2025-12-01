import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

def preprocess_data(df):
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.month
    df['Year'] = df['Date'].dt.year
    return df

def load_data():
    return pd.read_csv("C:\Users\Jananishree G\Downloads\archive.zip")

def plot_line(df):
    fig = px.line(df, x="Date", y="Consumption (MWh)", color="Region")
    st.plotly_chart(fig)

def plot_heatmap(df):
    pivot = df.pivot_table(index="Region", columns="Month", values="Consumption (MWh)", aggfunc="mean")
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(pivot, annot=True, cmap="YlGnBu")
    st.pyplot(fig)

def plot_box(df):
    fig, ax = plt.subplots()
    sns.boxplot(x="Month", y="Consumption (MWh)", data=df)
    st.pyplot(fig)

st.title("⚡ Energy Consumption Tracker")
df = load_data()
df = preprocess_data(df)

st.subheader("1. Energy Consumption Over Time")
plot_line(df)

st.subheader("2. Monthly Average Consumption by Region")
plot_heatmap(df)

st.subheader("3. Monthly Consumption Distribution")
plot_box(df)
