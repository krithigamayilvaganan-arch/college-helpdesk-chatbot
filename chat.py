import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",      # XAMPP default = empty
        database="chatbot"
    )
def save_user(name, email, percentage):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO users (name, email, percentage12) VALUES (%s, %s, %s)"
    values = (name, email, percentage)

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()