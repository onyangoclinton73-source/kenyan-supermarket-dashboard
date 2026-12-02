import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(page_title="Kenyan Supermarket Sales Dashboard", page_icon="🛒", layout="wide")

st.title("🛒 Kenyan Supermarket Sales Dashboard")
st.caption("Interactive sales performance analysis | Sample educational dataset | Currency: KES")

@st.cache_data
def load_data(uploaded_file=None):
    if uploaded_file is not None:
        data = pd.read_csv(uploaded_file)
    else:
        data = pd.read_csv(Path(__file__).parent / "supermarket_sales.csv")
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    required = {"date", "branch", "category", "product", "quantity", "sales_kes", "payment_method"}
    missing = required.difference(data.columns)
    if missing:
        st.error("The uploaded CSV is missing required columns: " + ", ".join(sorted(missing)))
        st.stop()
    data = data.dropna(subset=["date", "sales_kes"])
    return data

with st.sidebar:
    st.header("Dashboard controls")
    uploaded = st.file_uploader("Upload your own sales CSV (optional)", type=["csv"])
    data = load_data(uploaded)
    st.caption("Using uploaded data." if uploaded else "Using the included sample dataset.")
    min_date = data["date"].min().date()
    max_date = data["date"].max().date()
    selected_dates = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    branches = sorted(data["branch"].dropna().unique())
    selected_branches = st.multiselect("Branch", branches, default=branches)
    cats = sorted(data["category"].dropna().unique())
    selected_categories = st.multiselect("Product category", cats, default=cats)
    methods = sorted(data["payment_method"].dropna().unique())
    selected_methods = st.multiselect("Payment method", methods, default=methods)

if isinstance(selected_dates, tuple) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
elif isinstance(selected_dates, list) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = end_date = selected_dates

filtered = data[
    data["date"].dt.date.between(start_date, end_date)
    & data["branch"].isin(selected_branches)
    & data["category"].isin(selected_categories)
    & data["payment_method"].isin(selected_methods)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters. Please adjust the filters.")
    st.stop()

total_sales = filtered["sales_kes"].sum()
transactions = filtered["transaction_id"].nunique() if "transaction_id" in filtered else len(filtered)
units = filtered["quantity"].sum()
avg_sale = total_sales / transactions if transactions else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total sales", f"KES {total_sales:,.0f}")
c2.metric("Transactions", f"{transactions:,}")
c3.metric("Units sold", f"{units:,}")
c4.metric("Average transaction", f"KES {avg_sale:,.0f}")

st.divider()
left, right = st.columns(2)

monthly = filtered.set_index("date").resample("MS")["sales_kes"].sum().reset_index()
fig_trend = px.line(monthly, x="date", y="sales_kes", markers=True,
                    title="Monthly sales trend", labels={"date":"Month","sales_kes":"Sales (KES)"})
fig_trend.update_layout(hovermode="x unified")
left.plotly_chart(fig_trend, use_container_width=True)

by_category = filtered.groupby("category", as_index=False)["sales_kes"].sum().sort_values("sales_kes", ascending=False)
fig_cat = px.bar(by_category, x="category", y="sales_kes", color="category",
                 title="Sales by product category", labels={"category":"Category","sales_kes":"Sales (KES)"})
fig_cat.update_layout(showlegend=False, xaxis_title="")
right.plotly_chart(fig_cat, use_container_width=True)

left2, right2 = st.columns(2)
by_branch = filtered.groupby("branch", as_index=False)["sales_kes"].sum().sort_values("sales_kes", ascending=False)
fig_branch = px.bar(by_branch, x="branch", y="sales_kes", color="branch",
                    title="Branch performance", labels={"branch":"Branch","sales_kes":"Sales (KES)"})
fig_branch.update_layout(showlegend=False, xaxis_title="")
left2.plotly_chart(fig_branch, use_container_width=True)

payment = filtered.groupby("payment_method", as_index=False)["sales_kes"].sum()
fig_pay = px.pie(payment, names="payment_method", values="sales_kes", hole=.45,
                 title="Sales by payment method")
right2.plotly_chart(fig_pay, use_container_width=True)

st.subheader("Top-selling products")
top_products = (filtered.groupby("product", as_index=False)
                .agg(units_sold=("quantity","sum"), sales_kes=("sales_kes","sum"))
                .sort_values("sales_kes", ascending=False).head(10))
st.dataframe(top_products.style.format({"sales_kes":"KES {:,.2f}"}), use_container_width=True, hide_index=True)

with st.expander("View filtered transaction records"):
    st.dataframe(filtered.sort_values("date", ascending=False), use_container_width=True, hide_index=True)
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("Download filtered data as CSV", csv, "filtered_supermarket_sales.csv", "text/csv")

st.info("Academic note: This dashboard uses a simulated dataset created for the Module 6 mini-project. Replace it with verified data if your assignment requires real organizational records.")
