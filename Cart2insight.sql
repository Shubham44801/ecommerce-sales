create DATABASE Cart2insight ;
use cart2insight ;
create table Customers (
customer_id varchar(50) PRIMARY key, 
customr_unique_id varchar(50),
customer_zip_code_prefix int,
customer_city varchar(100),
customer_state varchar(10));
alter table customers change customr_unique_id customer_unique_id varchar(50);

create table Sellers(
seller_id varchar(50) primary key,
seller_zip_code_prefix int,
seller_city varchar(100),
seller_state varchar(10));

create table Products (
product_id varchar(50) primary key,
product_category_name varchar(100),
product_name_length float,
product_description_length float,
product_photos_qty float,
product_weight_g float,
product_length_cm float,
product_height_cm float,
product_width_cm float);

create table category_translation(
product_category_name varchar(100) primary key,
product_category_name_english varchar(200));

create table geolocation (
geolocation_zip_code_prefix int,
geolocation_lat double,
geolocation_lng double,
geolocation_city varchar (100),
geolocation_state varchar(10));

------------------------------------------------
create  table orders (
order_id varchar(50) primary key,
customer_id varchar(50),
order_status varchar(30),
order_purchase_timestamp datetime,
order_approved_at datetime,
order_delivered_carrier_date datetime,
order_delivered_customer_date datetime,
order_estimated_deliverey_date datetime,
foreign key (customer_id) references customers(customer_id));
alter table orders change order_estimated_deliverey_date order_estimated_delivery_date datetime;

create table order_items (
order_id varchar(50),
order_item_id int,
product_id varchar(50),
seller_id varchar(50),
shipping_limit_date datetime,
price decimal(10,2),
freight_value decimal(10,2),
primary key (order_id, order_item_id),
foreign key (order_id) references orders(order_id),
foreign key(order_id) references orders(order_id),
foreign key (product_id) references products(product_id),
foreign key (seller_id) references sellers(seller_id));

create table order_payments(
order_id varchar(50),
payment_sequential int,
payment_type varchar(30),
payment_installments int,
payment_value decimal(10, 2),
primary key (order_id, payment_sequential),
foreign key (order_id) references orders(order_id));


create table order_reviews (
review_id varchar(50),
order_id varchar(50),
review_score int,
review_comment_title text,
review_comment_message text,
review_creation_date datetime,
review_answer_timestamp datetime,
primary key (review_id, order_id),
foreign key (order_id) references orders(order_id)

use cart2insight;
alter table orders
add column purchase_year int,
add column purchase_month int,
add column purchase_day_name varchar(20),
add column purchase_hour int,
add column actual_delivery_days float,
add column estimated_delivery_days float,
add column shipping_transit_days float,
add column delivery_diff_days float;

alter table order_reviews
add column response_time_hours float,
add column response_time_days float,
add column is_same_day_response int,


