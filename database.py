import mysql.connector


class Database:

    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="student_db"
            )

            self.cursor = self.connection.cursor()

            print("Database connected successfully!")

        except mysql.connector.Error as e:
            print("Error connecting to database:", e)

    def close_connection(self):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
            print("Database connection closed.")


if __name__ == "__main__":
    db = Database()
    db.close_connection()