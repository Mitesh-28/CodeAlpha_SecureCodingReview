
import sqlite3
import os
from secure_code import hash_password, login

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password_hash BLOB,
    salt BLOB
)
""")

salt = os.urandom(16)
password = "TestPassword123"
password_hash = hash_password(password, salt)

cursor.execute(
    "INSERT OR REPLACE INTO users VALUES (?, ?, ?)",
    ("testuser", password_hash, salt)
)

connection.commit()
connection.close()

print("TEST 1: Correct password")
login("testuser", "TestPassword123")

print("\nTEST 2: Incorrect password")
login("testuser", "WrongPassword")
