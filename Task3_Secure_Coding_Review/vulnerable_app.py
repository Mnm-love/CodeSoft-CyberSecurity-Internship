import sqlite3
import subprocess

ADMIN_PASSWORD = "SuperSecretPassword123!"

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()

def ping_host(hostname):
    subprocess.call("ping -n 1 " + hostname, shell=True)
