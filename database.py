
import os

import mysql.connector
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# MySQL database configuration
DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "port": int(os.getenv("MYSQL_PORT", "3306")),
    "database": os.getenv("MYSQL_DATABASE", "python_learning"),
    "user": os.getenv("MYSQL_USER", "python_learning_app"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "connection_timeout": 5
}


# Connect to MySQL database
def get_connection():
    if not DB_CONFIG["password"]:
        raise RuntimeError("MYSQL_PASSWORD is missing from .env file.")

    connection = mysql.connector.connect(**DB_CONFIG)

    if connection.is_connected():
        print("Connected to MySQL database.")

    return connection






