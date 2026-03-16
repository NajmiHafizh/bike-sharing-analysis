import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Bike Sharing Dashboard", layout="wide")

# Load data
df = pd.read_csv("main_data.csv")

st.title("Bike Sharing Dashboard")

# Sidebar filter
st.sidebar.header("Filter Data")

season = st.sidebar.multiselect(
    "Pilih Musim",
    options=df["season"].unique(),
    default=df["season"].unique()
)

weather = st.sidebar.multiselect(
    "Pilih Cuaca",
    options=df["weathersit"].unique(),
    default=df["weathersit"].unique()
)

filtered_df = df[(df["season"].isin(season)) & (df["weathersit"].isin(weather))]

# Total penyewaan
st.subheader("Total Penyewaan Sepeda")
st.metric("Total Rentals", int(filtered_df["cnt"].sum()))

# Visualisasi 1
st.subheader("Penyewaan Berdasarkan Musim")
fig, ax = plt.subplots()
sns.barplot(x="season", y="cnt", data=filtered_df, ax=ax)
st.pyplot(fig)

# Visualisasi 2
st.subheader("Penyewaan Berdasarkan Cuaca")
fig, ax = plt.subplots()
sns.barplot(x="weathersit", y="cnt", data=filtered_df, ax=ax)
st.pyplot(fig)

# Visualisasi 3
st.subheader("Tren Penyewaan Sepeda")
fig, ax = plt.subplots()
filtered_df.groupby("dteday")["cnt"].sum().plot(ax=ax)
plt.xticks(rotation=45)
st.pyplot(fig)

