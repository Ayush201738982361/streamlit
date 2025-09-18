import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🛒 Supermarket Daily Sales Dashboard")

if "sales_data" not in st.session_state:
    st.session_state.sales_data = pd.DataFrame(columns=["Product", "Quantity", "Price", "Revenue"])

st.subheader("➕ Enter Today's Sales")

with st.form("sales_form"):
    product = st.text_input("Product Name")
    quantity = st.number_input("Quantity Sold", min_value=1, step=1)
    price = st.number_input("Price per Unit", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("Add Sale")

    if submitted and product.strip() != "":
        revenue = quantity * price
        new_entry = pd.DataFrame([[product, quantity, price, revenue]],
                                 columns=["Product", "Quantity", "Price", "Revenue"])
        st.session_state.sales_data = pd.concat([st.session_state.sales_data, new_entry], ignore_index=True)
        st.success(f"✅ Added: {product} - {quantity} x {price} = {revenue:.2f}")

st.subheader("📊 Sales Summary")


if not st.session_state.sales_data.empty:
    st.dataframe(st.session_state.sales_data)

    # Total revenue
    total_revenue = st.session_state.sales_data["Revenue"].sum()
    st.metric("💰 Total Revenue for the Day", f"${total_revenue:,.2f}")

    # Bar chart
    st.subheader("📈 Revenue by Product")
    revenue_summary = st.session_state.sales_data.groupby("Product")["Revenue"].sum().reset_index()

    fig, ax = plt.subplots()
    ax.bar(revenue_summary["Product"], revenue_summary["Revenue"])
    ax.set_xlabel("Product")
    ax.set_ylabel("Revenue ($)")
    ax.set_title("Products vs Revenue")
    plt.xticks(rotation=45)
    st.pyplot(fig)
else:
    st.info("No sales recorded yet. Please add sales above.")
