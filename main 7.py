
import mysql.connector

db = mysql.connector.connect(
    host="college-db",
    user="root",
    password="root123",
    database="college"
)

cursor = db.cursor()

cursor.execute("SELECT DATABASE()")

result = cursor.fetchone()

print("Successfully connected to MySQL!")
print("Database:", result[0])

db.close()
