import tkinter as tk
from tkinter import ttk, messagebox

from students import Student


class StudentInformationSystem:

    def __init__(self, root):

        self.root = root

        self.root.title("Student Information System")
        self.root.geometry("1150x700")
        self.root.minsize(1000, 650)

        self.student = Student()

        self.setup_style()
        self.create_header()
        self.create_form()
        self.create_buttons()
        self.create_table()

        self.load_students()

    # ---------------- STYLE ----------------

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=32,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 10, "bold"),
            padding=8
        )

        style.configure(
            "TCombobox",
            padding=5
        )

    # ---------------- HEADER ----------------

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#1f4e78",
            height=80
        )

        header.pack(fill="x")

        title = tk.Label(
            header,
            text="STUDENT INFORMATION SYSTEM",
            font=("Arial", 24, "bold"),
            bg="#1f4e78",
            fg="white"
        )

        title.pack(pady=(15, 0))

        subtitle = tk.Label(
            header,
            text="Manage student records efficiently",
            font=("Arial", 10),
            bg="#1f4e78",
            fg="white"
        )

        subtitle.pack()

    # ---------------- FORM ----------------

    def create_form(self):

        form_frame = tk.LabelFrame(
            self.root,
            text=" Student Details ",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=15
        )

        form_frame.pack(
            fill="x",
            padx=25,
            pady=20
        )

        # Student ID

        tk.Label(
            form_frame,
            text="Student ID"
        ).grid(row=0, column=0, padx=10, pady=8)

        self.id_entry = ttk.Entry(
            form_frame,
            width=25
        )

        self.id_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=8
        )

        # Name

        tk.Label(
            form_frame,
            text="Name"
        ).grid(row=0, column=2, padx=10, pady=8)

        self.name_entry = ttk.Entry(
            form_frame,
            width=25
        )

        self.name_entry.grid(
            row=0,
            column=3,
            padx=10,
            pady=8
        )

        # Age

        tk.Label(
            form_frame,
            text="Age"
        ).grid(row=1, column=0, padx=10, pady=8)

        self.age_entry = ttk.Entry(
            form_frame,
            width=25
        )

        self.age_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=8
        )

        # Gender

        tk.Label(
            form_frame,
            text="Gender"
        ).grid(row=1, column=2, padx=10, pady=8)

        self.gender_combo = ttk.Combobox(
            form_frame,
            values=[
                "Male",
                "Female",
                "Other"
            ],
            state="readonly",
            width=23
        )

        self.gender_combo.grid(
            row=1,
            column=3,
            padx=10,
            pady=8
        )

        # Course

        tk.Label(
            form_frame,
            text="Course"
        ).grid(row=2, column=0, padx=10, pady=8)

        self.course_combo = ttk.Combobox(
            form_frame,
            values=[
                "B.Tech CSE",
                "B.Tech ECE",
                "B.Tech EEE",
                "B.Tech ME",
                "BCA",
                "MCA"
            ],
            state="readonly",
            width=23
        )

        self.course_combo.grid(
            row=2,
            column=1,
            padx=10,
            pady=8
        )

        # Semester

        tk.Label(
            form_frame,
            text="Semester"
        ).grid(row=2, column=2, padx=10, pady=8)

        self.semester_combo = ttk.Combobox(
            form_frame,
            values=[
                "1",
                "2",
                "3",
                "4",
                "5",
                "6",
                "7",
                "8"
            ],
            state="readonly",
            width=23
        )

        self.semester_combo.grid(
            row=2,
            column=3,
            padx=10,
            pady=8
        )

        # Email

        tk.Label(
            form_frame,
            text="Email"
        ).grid(row=3, column=0, padx=10, pady=8)

        self.email_entry = ttk.Entry(
            form_frame,
            width=25
        )

        self.email_entry.grid(
            row=3,
            column=1,
            padx=10,
            pady=8
        )

        # Phone

        tk.Label(
            form_frame,
            text="Phone"
        ).grid(row=3, column=2, padx=10, pady=8)

        self.phone_entry = ttk.Entry(
            form_frame,
            width=25
        )

        self.phone_entry.grid(
            row=3,
            column=3,
            padx=10,
            pady=8
        )

    # ---------------- BUTTONS ----------------

    def create_buttons(self):

        button_frame = tk.Frame(self.root)

        button_frame.pack(pady=5)

        ttk.Button(
            button_frame,
            text="Add Student",
            command=self.add_student
        ).grid(row=0, column=0, padx=8)

        ttk.Button(
            button_frame,
            text="Update",
            command=self.update_student
        ).grid(row=0, column=1, padx=8)

        ttk.Button(
            button_frame,
            text="Delete",
            command=self.delete_student
        ).grid(row=0, column=2, padx=8)

        ttk.Button(
            button_frame,
            text="Search",
            command=self.search_student
        ).grid(row=0, column=3, padx=8)

        ttk.Button(
            button_frame,
            text="Show All",
            command=self.load_students
        ).grid(row=0, column=4, padx=8)

        ttk.Button(
            button_frame,
            text="Clear",
            command=self.clear_fields
        ).grid(row=0, column=5, padx=8)

    # ---------------- TABLE ----------------

    def create_table(self):

        table_frame = tk.Frame(self.root)

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        columns = (
            "ID",
            "Name",
            "Age",
            "Gender",
            "Course",
            "Semester",
            "Email",
            "Phone"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        widths = {
            "ID": 60,
            "Name": 140,
            "Age": 60,
            "Gender": 90,
            "Course": 120,
            "Semester": 80,
            "Email": 180,
            "Phone": 120
        }

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.table.bind(
            "<ButtonRelease-1>",
            self.select_student
        )

    # ---------------- ADD ----------------

    def add_student(self):

        name = self.name_entry.get()
        age = self.age_entry.get()
        gender = self.gender_combo.get()
        course = self.course_combo.get()
        semester = self.semester_combo.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()

        if not name or not age or not gender or not course or not semester:

            messagebox.showwarning(
                "Missing Information",
                "Please fill all required fields."
            )

            return

        try:

            age = int(age)
            semester = int(semester)

            self.student.add_student(
                name,
                age,
                gender,
                course,
                semester,
                email,
                phone
            )

            messagebox.showinfo(
                "Success",
                "Student added successfully!"
            )

            self.clear_fields()
            self.load_students()

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Age must be a number."
            )

    # ---------------- LOAD ----------------

    def load_students(self):

        for row in self.table.get_children():

            self.table.delete(row)

        students = self.student.view_students()

        for student in students:

            self.table.insert(
                "",
                "end",
                values=student
            )

    # ---------------- SELECT ----------------

    def select_student(self, event):

        selected = self.table.focus()

        if not selected:
            return

        values = self.table.item(
            selected,
            "values"
        )

        self.clear_entries_only()

        self.id_entry.insert(0, values[0])
        self.name_entry.insert(0, values[1])
        self.age_entry.insert(0, values[2])

        self.gender_combo.set(values[3])
        self.course_combo.set(values[4])
        self.semester_combo.set(values[5])

        self.email_entry.insert(0, values[6])
        self.phone_entry.insert(0, values[7])

    # ---------------- UPDATE ----------------

    def update_student(self):

        student_id = self.id_entry.get()

        if not student_id:

            messagebox.showwarning(
                "Warning",
                "Select a student first."
            )

            return

        try:

            self.student.update_student(
                student_id,
                self.name_entry.get(),
                int(self.age_entry.get()),
                self.gender_combo.get(),
                self.course_combo.get(),
                int(self.semester_combo.get()),
                self.email_entry.get(),
                self.phone_entry.get()
            )

            messagebox.showinfo(
                "Success",
                "Student updated successfully!"
            )

            self.clear_fields()
            self.load_students()

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid numbers."
            )

    # ---------------- DELETE ----------------

    def delete_student(self):

        student_id = self.id_entry.get()

        if not student_id:

            messagebox.showwarning(
                "Warning",
                "Select a student first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this student?"
        )

        if confirm:

            self.student.delete_student(
                student_id
            )

            messagebox.showinfo(
                "Deleted",
                "Student deleted successfully!"
            )

            self.clear_fields()
            self.load_students()

    # ---------------- SEARCH ----------------

    def search_student(self):

        student_id = self.id_entry.get()

        if not student_id:

            messagebox.showwarning(
                "Search",
                "Enter a Student ID."
            )

            return

        student = self.student.search_student(
            student_id
        )

        if student:

            for row in self.table.get_children():

                self.table.delete(row)

            self.table.insert(
                "",
                "end",
                values=student
            )

        else:

            messagebox.showinfo(
                "Search Result",
                "Student not found."
            )

    # ---------------- CLEAR ----------------

    def clear_entries_only(self):

        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)

        self.gender_combo.set("")
        self.course_combo.set("")
        self.semester_combo.set("")

        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

    def clear_fields(self):

        self.clear_entries_only()

        self.load_students()


# ---------------- MAIN ----------------

if __name__ == "__main__":

    root = tk.Tk()

    app = StudentInformationSystem(root)

    root.mainloop()