
import sqlite3
import os
import hashlib
import hmac

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        200000
    )

def login(username, password):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT password_hash, salt FROM users WHERE username = ?",
            (username,)
        )

        result = cursor.fetchone()

        if result:
            stored_hash, salt = result
            entered_hash = hash_password(password, salt)

            if hmac.compare_digest(stored_hash, entered_hash):
                print("Login successful")
            else:
                print("Invalid username or password")
        else:
            print("Invalid username or password")

    finally:
        connection.close()
