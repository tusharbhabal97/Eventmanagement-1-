import os
import mysql.connector


DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "tushar123456"),
    "database": os.getenv("DB_NAME", "event_management"),
    "port": int(os.getenv("DB_PORT", "3306")),
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)
