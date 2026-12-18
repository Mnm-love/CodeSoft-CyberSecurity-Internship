import os
import sqlite3
import subprocess

ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")

def get_user(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return cursor.fetchall()

def ping_host(hostname):
    subprocess.run(["ping", "-n", "1", hostname], shell=False, check=True)
