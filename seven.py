import pyodbc
from tkinter import *
from tkinter import messagebox


# ---------- DATABASE CONNECTION ----------
try:
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 16 for SQL Server};'
        'SERVER=DESKTOP-MM9P7LR;'
        'DATABASE=StudentDB;'
        'Trusted_Connection=yes;'
    )
    cursor = conn.cursor()

except Exception as e:
    messagebox.showerror("Connection Error", str(e))


# ---------- ADD STUDENT ----------
def add_student():
    try:
        name = entry_name.get()
        age = entry_age.get()
        grade = entry_grade.get()

        if not name or not age or not grade:
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        cursor.execute(
            "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
            (name, age, grade)
        )
        conn.commit()

        messagebox.showinfo("Success", "Student added successfully!")

        entry_name.delete(0, END)
        entry_age.delete(0, END)
        entry_grade.delete(0, END)

    except Exception as e:
        messagebox.showerror("Database Error", str(e))


# ---------- SHOW STUDENTS ----------
def show_students():
    try:
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        win = Toplevel(root)
        win.title("All Students")
        win.geometry("400x300")

        text_area = Text(win, width=50, height=20)
        text_area.pack()

        for row in rows:
            text_area.insert(END, f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Grade: {row[3]}\n")

    except Exception as e:
        messagebox.showerror("Database Error", str(e))


# ---------- GUI ----------
root = Tk()
root.title("Student Entry Form")
root.geometry("350x300")

Label(root, text="Student Name:").pack()
entry_name = Entry(root, width=30)
entry_name.pack()

Label(root, text="Age:").pack()
entry_age = Entry(root, width=30)
entry_age.pack()

Label(root, text="Grade:").pack()
entry_grade = Entry(root, width=30)
entry_grade.pack()

Button(root, text="Add Student to Database", command=add_student).pack(pady=10)
Button(root, text="Show Entered Students", command=show_students).pack(pady=10)

root.mainloop()