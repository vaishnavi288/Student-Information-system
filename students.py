from database import Database


class Student:

    def __init__(self):
        self.db = Database()

    # Add student
    def add_student(self, name, age, gender, course, semester, email, phone):
        try:
            query = """
                INSERT INTO students
                (name, age, gender, course, semester, email, phone)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """

            values = (name, age, gender, course, semester, email, phone)

            self.db.cursor.execute(query, values)
            self.db.connection.commit()

            print("Student added successfully!")

        except Exception as e:
            print("Error adding student:", e)

    # View all students
    def view_students(self):
        try:
            query = "SELECT * FROM students"

            self.db.cursor.execute(query)

            students = self.db.cursor.fetchall()

            return students

        except Exception as e:
            print("Error fetching students:", e)
            return []

    # Search student
    def search_student(self, student_id):
        try:
            query = "SELECT * FROM students WHERE student_id = %s"

            self.db.cursor.execute(query, (student_id,))

            student = self.db.cursor.fetchone()

            return student

        except Exception as e:
            print("Error searching student:", e)
            return None

    # Update student
    def update_student(
        self,
        student_id,
        name,
        age,
        gender,
        course,
        semester,
        email,
        phone
    ):
        try:
            query = """
                UPDATE students
                SET name=%s,
                    age=%s,
                    gender=%s,
                    course=%s,
                    semester=%s,
                    email=%s,
                    phone=%s
                WHERE student_id=%s
            """

            values = (
                name,
                age,
                gender,
                course,
                semester,
                email,
                phone,
                student_id
            )

            self.db.cursor.execute(query, values)
            self.db.connection.commit()

            print("Student updated successfully!")

        except Exception as e:
            print("Error updating student:", e)

    # Delete student
    def delete_student(self, student_id):
        try:
            query = "DELETE FROM students WHERE student_id = %s"

            self.db.cursor.execute(query, (student_id,))
            self.db.connection.commit()

            print("Student deleted successfully!")

        except Exception as e:
            print("Error deleting student:", e)



