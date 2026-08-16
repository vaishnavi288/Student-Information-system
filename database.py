import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


class Database:

    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME")
            )

            self.cursor = self.connection.cursor()

            print("Database connected successfully!")

        except mysql.connector.Error as e:
            print("Database connection failed:", e)

    def close_connection(self):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database connection closed.")