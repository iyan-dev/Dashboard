import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(page_title="Dashboard Penjualan", layout="wide")

st.title("📊 Dashboard Penjualan Interaktif")
st.write("Aplikasi dashboard penjualan sederhana berbasis **Python & Streamlit**")

# ======================
# DATA DUMMY PENJUALAN
# ======================
data = {
    "Tanggal": pd.date_range(start="2025-01-01", periods=30, freq="D"),
    "Produk": ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"] * 6,
    "Jumlah": [5, 10, 7, 3, 2] * 6,
    "Harga": [8000000, 150000, 300000, 2500000, 1800000] * 6
}

df = pd.DataFrame(data)
df["Total"] = df["Jumlah"] * df["Harga"]

# ======================
# SIDEBAR FILTER
# ======================
st.sidebar.header("🔎 Filter Data")

produk = st.sidebar.multiselect(
    "Pilih Produk",
    options=df["Produk"].unique(),
    default=df["Produk"].unique()
)

tanggal = st.sidebar.date_input(
    "Rentang Tanggal",
    [df["Tanggal"].min(), df["Tanggal"].max()]
)

# Filter data
filtered_df = df[
    (df["Produk"].isin(produk)) &
    (df["Tanggal"].between(pd.to_datetime(tanggal[0]), pd.to_datetime(tanggal[1])))
]

# ======================
# METRIK UTAMA
# ======================
col1, col2, col3 = st.columns(3)

col1.metric("Total Pendapatan", f"Rp {filtered_df['Total'].sum():,.0f}")
col2.metric("Total Produk Terjual", filtered_df["Jumlah"].sum())
col3.metric("Jumlah Transaksi", filtered_df.shape[0])

st.divider()

# ======================
# TABEL DATA
# ======================
st.subheader("📋 Data Penjualan")
st.dataframe(filtered_df, use_container_width=True)

# ======================
# GRAFIK PENJUALAN
# ======================
st.subheader("📈 Grafik Total Penjualan per Tanggal")

grouped = filtered_df.groupby("Tanggal")["Total"].sum()

fig, ax = plt.subplots()
ax.plot(grouped.index, grouped.values)
ax.set_xlabel("Tanggal")
ax.set_ylabel("Total Penjualan")
ax.set_title("Trend Penjualan Harian")
plt.xticks(rotation=45)

st.pyplot(fig)

# ======================
# GRAFIK PRODUK TERLARIS
# ======================
st.subheader("🏆 Produk Terlaris")

produk_terlaris = filtered_df.groupby("Produk")["Jumlah"].sum()

fig2, ax2 = plt.subplots()
ax2.bar(produk_terlaris.index, produk_terlaris.values)
ax2.set_xlabel("Produk")
ax2.set_ylabel("Jumlah Terjual")
ax2.set_title("Penjualan per Produk")

st.pyplot(fig2)

st.success("Dashboard berhasil dimuat 🚀")
