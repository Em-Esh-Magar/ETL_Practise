# 🛠️ ETL Practice Project
A Python-based ETL pipeline project that extracts data from CSV, transforms it using Pandas, and loads it into a MySQL database.


![Python](https://img.shields.io/badge/Python-3.13-blue)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange)
![Status](https://img.shields.io/badge/Status-Active-success)


## 🏗️ Tech Stack
- **Language:** Python (Pandas, SQLAlchemy, PyMySQL)
- **Database:** MySQL
- **Libraries:** pandas, sqlalchemy, pymysql



## 🗂️ Database Schema

Table: `customer_data`

| Column          | Type    | Description                |
|-----------------|---------|----------------------------|
| CustomerID      | INT     | Unique customer identifier |
| Age             | INT     | Customer age              |
| SpendingScore   | FLOAT   | Spending score (1–100)    |
| Age_Category    | STRING  | Derived age group         |


+--------------------+--------+------+------+-------------+
| Field              | Type   |        Description        |
+--------------------+--------+------+------+-------------+
| Income_Category    | text   | Derived Income group      |
| Spending_Category  | text   | Derived Speding group     |
| Saving             | double | Derived saving classified |
| Age_Category       | text   | Derived age group         |    
| Loyalty            | text   | Classified Based on years |  
+--------------------+--------+------+-----+-------------+
