import streamlit as st

# =============================
# DASHBOARD PENJUALAN SEDERHANA
# TANPA PANDAS / MATPLOTLIB
# =============================

st.set_page_config(page_title="Dashboard Penjualan", layout="wide")

st.title("📊 Dashboard Penjualan Sederhana")
st.write("Versi paling sederhana: **tanpa pandas, tanpa matplotlib**")

# -----------------------------
# DATA PENJUALAN (DATA DUMMY)
# -----------------------------
penjualan = [
    {"tanggal": "2025-01-01", "produk": "Laptop", "jumlah": 2, "harga": 8000000},
    {"tanggal": "2025-01-02", "produk": "Mouse", "jumlah": 5, "harga": 150000},
    {"tanggal": "2025-01-03", "produk": "Keyboard", "jumlah": 3, "harga": 300000},
    {"tanggal": "2025-01-04", "produk": "Monitor", "jumlah": 1, "harga": 2500000},
    {"tanggal": "2025-01-05", "produk": "Printer", "jumlah": 1, "harga": 1800000},
]

# Hitung total per transaksi
for p in penjualan:
    p["total"] = p["jumlah"] * p["harga"]

# -----------------------------
# SIDEBAR FILTER
# -----------------------------
st.sidebar.header("Filter Produk")

produk_list = sorted(list(set(p["produk"] for p in penjualan)))
produk_dipilih = st.sidebar.multiselect(
    "Pilih Produk",
    produk_list,
    default=produk_list
)

# Filter manual (tanpa pandas)
data_filter = [p for p in penjualan if p["produk"] in produk_dipilih]

# -----------------------------
# METRIK
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Pendapatan", f"Rp {sum(p['total'] for p in data_filter):,}")
col2.metric("Total Barang Terjual", sum(p['jumlah'] for p in data_filter))
col3.metric("Jumlah Transaksi", len(data_filter))

st.divider()

# -----------------------------
# TABEL DATA
# -----------------------------
st.subheader("📋 Data Penjualan")
st.table(data_filter)

# -----------------------------
# GRAFIK SEDERHANA (BUILT-IN STREAMLIT)
# -----------------------------
st.subheader("📈 Grafik Total Penjualan")

total_penjualan = [p["total"] for p in data_filter]
st.line_chart(total_penjualan)

st.success("Aplikasi berjalan tanpa library tambahan 🎉")
