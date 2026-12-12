
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

st.set_page_config(page_title="Cart2insights", layout="wide")
st.title("Cart2insights Dashboard")
#Connect to My Sql
engine= create_engine("mysql+mysqlconnector://root:"your_password"@localhost:3306/Cart2insight")

def query(sql):
    return pd.read_sql(sql,engine)

# 2. sidebar filter
states= query("SELECT DISTINCT customer_state FROM customers ORDER BY customer_state")["customer_state"].tolist()
state = st.sidebar.selectbox("Filter by State", ["All"] + states)
where = "" if state == "All" else f" WHERE c.customer_state = '{state}'"

#3. KPI's(Business oerview)
st.header("1. Business Overview")
kpi = query(f"""
SELECT ROUND(SUM(oi.price), 2) AS rev, COUNT(DISTINCT o.order_id) AS orders,
COUNT(DISTINCT c.customer_unique_id) AS custs, 
COUNT(DISTINCT oi.seller_id)  AS sellers,
ROUND(SUM(oi.price) / COUNT(DISTINCT o.order_id), 2) AS aov,
ROUND(AVG(r.review_score), 2) AS rating
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN customers c ON o.customer_id = c.customer_id
LEFT JOIN order_reviews r ON o.order_id = r.order_id{where}""").iloc[0]
c1,c2,c3 = st.columns(3)
c1.metric("Total Revenue", f"${kpi['rev']:,.0f}")
c2.metric("Total Orders", f"{int(kpi['orders']):,}")
c3.metric("Total Customers", f"{int(kpi['custs']):,}")

c4,c5,c6 =st.columns(3)
c4.metric("Total Sellers", f"{int(kpi['sellers']):,}")
c5.metric("Avg Order Value", f"${kpi['aov']:.2f}")
c6.metric("Avg Review Score", f"{kpi['rating']}⭐")

#4. Monthly trend charts(Sales Analysis)
st.subheader("2. Monthly Revenue Trend")
trend = query(f"""
SELECT DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS month, SUM(oi.price) AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN customers c ON o.customer_id = c.customer_id{where}
GROUP BY month ORDER BY month""")
st.line_chart(trend.set_index("month"))

# 5. Customer Analysis
st.header("3. Customer Analysis")
top_custs = query(f"""
SELECT C.customer_unique_id, c.customer_state, COUNT(DISTINCT o.order_id) AS total_orders,
ROUND(SUM(oi.price), 2) AS total_spent 
FROM customers c
JOIN orders o ON c.customer_id= o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id{where}
GROUP BY c.customer_unique_id, c.customer_state
HAVING total_spent >(SELECT AVG(price) FROM order_items)
ORDER BY total_spent DESC LIMIT 10""")
st.dataframe(top_custs, use_container_width=True)

# 6. Seller & Product Analysis
st.header("4. Seller & Product Analysis")
col_a,col_b = st.columns([1.4, 1])
with col_a:
    st.subheader("Top 10 Product Categories by Revenue")
    top_cats= query("""
SELECT p.product_category_name AS category, ROUND(SUM(oi.price), 2) AS revenue,
RANK() OVER(ORDER BY SUM(oi.price)DESC) AS sales_rank
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
WHERE p.product_category_name IS NOT NULL
GROUP BY category ORDER BY revenue DESC LIMIT 10""")
st.bar_chart(top_cats.set_index("category")["revenue"], height=400)

with col_b:
    top_sellers = query("""
    SELECT oi.seller_id, COUNT(DISTINCT o.order_id) AS orders,
    ROUND(AVG(r.review_score), 2) AS avg_rating
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.order_id
    JOIN order_reviews r ON o.order_id = r.order_id
    GROUP BY oi.seller_id
    HAVING COUNT(DISTINCT o.order_id) >=10
    ORDER BY avg_rating DESC, orders DESC LIMIT 10 """)
st.dataframe(top_sellers, use_container_width= True)

#7 Delivery Analysis
st.header("5. Delivery Analysis")
delivery = query("""
SELECT order_status, COUNT(*) AS total_orders,
ROUND(AVG(DATEDIFF(order_delivered_customer_date, order_purchase_timestamp)), 1) AS avg_delivery_days
FROM orders
WHERE order_delivered_customer_date IS NOT NULL
GROUP BY order_status""")
st.dataframe(delivery, use_container_width=True)

#8. Customer Experience & Reviews
st.header("6. Custome Experience & Reviews")
reviews = query("""
SELECT review_score, COUNT(*) AS review_count
FROM order_reviews
GROUP BY review_score ORDER BY review_score""")
st.bar_chart(reviews.set_index("review_score"))

#9. Executive Business Insights 
st.header(" Key Business Insights & Recommendations")
st.info("""
* **Customer Retention Opportunity:** Out of **95,398 unique customer**, there are **98,643 total orders**, meaning ~96.6% of shoppers are one time  buyers. Launching 
post purchase loyalty discounts and repeat buyer campaigns can unlock major recurring revenue.
* **Delivery Speed Protects Brand Ratings:** While the overall rating is strong(**4.03⭐**), late deliveries cause a severe **1.64-star drop**(4.21 on-time vs 2.57 late). 
Tightening carrier SLAs and setting realistic delivery buffers in slow states will safeguard customer satisfaction.)
* **Volume vs Value Category Strategy:** High-Volume categories like 'bed_bath_table' drive order count, while high-value categories like 'health_beauty' drive higher 
average spend($138.35 AOV overall). Use **product bundling** for high-volume items and **targeted ads/installments** for high value items.
* **Checkout & Payment Optimization:** Instant Payment methods ('credit_card', 'debit_card') achieve>97% delivery completion, whereas 'voucher' orders see a 
3x higher cancellation rate(1.99%) and 'boleto' slips have higher stockout drop-ofs. Streamlining voucher checkout and sending automated boleto payment reminders will
 boost completed sales.""")
