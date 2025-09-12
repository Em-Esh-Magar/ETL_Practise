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

| Column             | Type    | Description                        |
|--------------------|---------|------------------------------------|
| Income_Category    | TEXT    | Derived income group               |
| Spending_Category  | TEXT    | Derived spending group             |
| Saving             | DOUBLE  | Derived saving classification      |
| Age_Category       | TEXT    | Derived age group                  |
| Loyalty            | TEXT    | Classified based on customer years |

## 🚧 Future Improvements
- Add error handling for ETL failures.
- Support cloud databases (AWS RDS, PostgreSQL).
- Automate scheduling using Airflow.


