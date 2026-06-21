import streamlit as st
import mysql.connector

# DB Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Khu@1234",
    database="sales_db"
)
cursor = db.cursor()

st.set_page_config(page_title="Retail Sales System", layout="wide")

st.title("🛒 Retail Sales Entry System")

# Predefined options (based on your dataset)
gender_options = ["Male", "Female", "Other"]
age_groups = ["18-24", "25-34", "35-44", "45-54", "55+"]
segments = ["New", "Returning", "Loyal", "VIP"]
channels = ["Online", "In-Store", "Mobile App"]

with st.form("sales_form"):

    st.subheader("📦 Transaction Info")
    col1, col2 = st.columns(2)

    with col1:
        transaction_id = st.text_input("Transaction ID")
        transaction_date = st.date_input("Transaction Date")

    st.subheader("👤 Customer Info")
    col3, col4, col5 = st.columns(3)

    with col3:
        customer_id = st.text_input("Customer ID")

    with col4:
        customer_gender = st.selectbox("Gender", gender_options)

    with col5:
        customer_age_group = st.selectbox("Age Group", age_groups)

    customer_segment = st.selectbox("Customer Segment", segments)

    st.subheader("🛍️ Product Info")
    col6, col7, col8 = st.columns(3)

    with col6:
        product_id = st.text_input("Product ID")

    with col7:
        product_name = st.text_input("Product Name")

    with col8:
        category = st.text_input("Category")

    brand = st.text_input("Brand")

    st.subheader("💰 Sales Info")
    col9, col10, col11 = st.columns(3)

    with col9:
        quantity = st.number_input("Quantity", step=1)

    with col10:
        unit_price = st.number_input("Unit Price")

    with col11:
        discount_pct = st.number_input("Discount %", min_value=0.0, max_value=100.0)

    payment_method = st.text_input("Payment Method")
    sales_channel = st.selectbox("Sales Channel", channels)
    region = st.text_input("Region")

    submit = st.form_submit_button("Submit")

if submit:

    gross = quantity * unit_price
    discount = gross * (discount_pct / 100)
    sales_amount = gross - discount

    sql = """
    INSERT INTO retail_sales_dataset (
        transaction_id,
        transaction_date,
        customer_id,
        customer_gender,
        customer_age_group,
        customer_segment,
        product_id,
        product_name,
        category,
        brand,
        quantity,
        unit_price,
        discount_pct,
        sales_amount,
        payment_method,
        sales_channel,
        region
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        transaction_id,
        transaction_date,
        customer_id,
        customer_gender,
        customer_age_group,
        customer_segment,
        product_id,
        product_name,
        category,
        brand,
        quantity,
        unit_price,
        discount_pct,
        sales_amount,
        payment_method,
        sales_channel,
        region
    )

    try:
        cursor.execute(sql, values)
        db.commit()
        st.success("✅ Data inserted successfully")

    except Exception as e:
        st.error(f"❌ Error: {e}")