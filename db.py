import mysql.connector
import json

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="sigmaaldrich"
)

mycursor = mydb.cursor()

query = """
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,

    mainCategory VARCHAR(255),
    subCategory VARCHAR(255),
    product VARCHAR(255),

    title VARCHAR(500),
    product_url TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""
mycursor.execute(query)

def insert_product_data(data):
    mycursor = mydb.cursor()
    
    query = """
    INSERT INTO products (
        mainCategory,
        subCategory,
        product,
        title,
        product_url
    ) VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        data.get("mainCategory"),
        data.get("subCategory"),
        data.get("product"),
        data.get("title"),
        data.get("url")
    )

    mycursor.execute(query, values)