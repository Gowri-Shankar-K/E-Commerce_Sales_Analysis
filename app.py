import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("📊 E-Commerce Analytics Dashboard Pro")
st.caption("Business insights from Online Retail data")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("OnlineRetail.csv", encoding="ISO-8859-1")

# ---------------- CLEANING ----------------
df = df.dropna()
df = df[df['Quantity'] > 0]

df['Revenue'] = df['Quantity'] * df['UnitPrice']
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.title("🎛 Filters")

min_date = df['InvoiceDate'].min()
max_date = df['InvoiceDate'].max()

date_range = st.sidebar.date_input(
    "Select Date Range",
    [min_date, max_date]
)

df = df[
    (df['InvoiceDate'].dt.date >= date_range[0]) &
    (df['InvoiceDate'].dt.date <= date_range[1])
]

# ---------------- KPI SECTION ----------------
st.divider()

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Revenue", f"{df['Revenue'].sum():,.0f}")
col2.metric("🧾 Total Orders", df['InvoiceNo'].nunique())
col3.metric("📦 Total Products Sold", df['Quantity'].sum())
col4.metric("🛍 Unique Products", df['Description'].nunique())

st.divider()

# ---------------- TOP PRODUCTS ----------------
st.subheader("🏆 Top Selling Products")

top_products = df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10)

col1, col2 = st.columns(2)

with col1:
    st.write(top_products)

with col2:
    fig, ax = plt.subplots()
    top_products.plot(kind='bar', ax=ax)
    ax.set_ylabel("Quantity Sold")
    st.pyplot(fig)

st.divider()

# ---------------- REVENUE TREND ----------------
st.subheader("📈 Daily Revenue Trend")

daily_sales = df.groupby(df['InvoiceDate'].dt.date)['Revenue'].sum()

fig, ax = plt.subplots()
ax.plot(daily_sales.index, daily_sales.values)
ax.set_xlabel("Date")
ax.set_ylabel("Revenue")
st.pyplot(fig)

st.divider()

# ---------------- CATEGORY STYLE INSIGHT ----------------
st.subheader("💡 Business Insights")

st.success(f"""
✔ Total Revenue: {df['Revenue'].sum():,.0f}  
✔ Best selling product drives majority of sales  
✔ Revenue fluctuates daily based on order volume  
✔ Few products dominate overall sales (80/20 rule)  
""")

# ---------------- DOWNLOAD ----------------
csv = df.to_csv(index=False)

st.download_button(
    "📥 Download Filtered Data",
    csv,
    "ecommerce_filtered.csv",
    "text/csv"
)