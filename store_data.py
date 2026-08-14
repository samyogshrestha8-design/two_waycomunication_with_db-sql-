import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",          
        database="chat_db"
    )

def create_table(conn):
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS users(
        ID INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50) UNIQUE,
        password VARCHAR(100)
    )""")
    conn.commit()

def get_value(conn, user_name, user_pass):
    cur = conn.cursor()
    cur.execute("SELECT ID FROM users WHERE username = %s AND password = %s", (user_name, user_pass))
    result = cur.fetchone()
    return result is not None  

def add_value(conn, user_name, user_pass):
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users(username, password) VALUES (%s, %s)", (user_name, user_pass))
        conn.commit()
        return True
    except mysql.connector.IntegrityError:
        conn.rollback()
        return False
def check(conn,username):
    cur=conn.cursor()
    query = "SELECT 1 FROM users WHERE username = %s LIMIT 1"
    cur.execute(query,(username ,))
    return cur.fetchone() is not None
      
    

    

