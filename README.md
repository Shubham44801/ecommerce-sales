# Ecommerce-sales & Performance analytics(Cart2Insight)
An end-to-end data analytics and business intelligence project analyzing e-commerce order lifecycle,delivery performance, customer satisfaction, and revenue trends.
This repository covers data cleaning, feature engineering, statistical hypothesis testing, MYSQL database integration, and an interactive Streamlit KPI dashboard.

## Project Overview
The goal of this project is to uncover actionable business insights from multi-table  e-commerce transaction data(orders, orders items ,payments etc.) and present them through a live executive dashboard.

## Key Analytical Areas
*  Data Cleaning & Quality Assurance: Handles missing timestamps across order statuses, validated seller city_state consistency, and standarized datetime formats.
*  Feature Engineering: Created operational metrics including delivery duration(delivery_days), delivery duration(delivery_delay),support response time(response_time_hours), and time-based cohorts(year_month, day of week, hour)

### Statistical Hypothesis testing:
*  Two Sample T-Test: Evaluated the impact of on-time vs late deliveries on customer review_score.
*  One-way ANOVA: Tested statistically significant differences in item pricing across top product categories.

## Interactive Dashboard:
* Built a streamlit web application connected to a MYSQL database to monitor KPIs, filter performance by customer state, and visualize monthly order and revenue trends.

## Tech Stack
*  Programming & Data Analysis: Python, Pandas, Numpy.
* **Statistical Testing:** Scipy
*  Data Visualization: Matplotlib, Seaborn, Streamlit charts
*  Database: MYSQL(SQLAlchemy/ mysql-connector-python)
*  Web Application: Streamlit
  
## Set Up MYSQL Database
1. Create a MYSQL database named Cart2insight.
2. Run the SQL scripts in the SQL/ folder to create the tables and populate the cleaned e-commerce data.
3. Update the database connection credentials in app.py with your local MYSQL username and password.

## Key Insight Summary
*  Delivery Speed Drives Ratings: Orders delivered on or before the estimated delivery date achieve significantly higher customer review scores compared to delayed orders.
*  Regional & Category Dynamics: Revenue and delivery lead times vary noticeably across customer states and major product categories, highlighting opportunities for targeted logistics optimization.
*  Volume vs Value trends: Tracking monthly order volume alongside total revenue reveals seasonal demand spikes and shifts in average order value.



