import tkinter as tk
from tkinter import messagebox
from fpdf import FPDF

# Grade to GPA mapping
grade_to_gpa = {
    "A+": 4.0, "A": 3.7, "B": 3.0,
    "C": 2.0, "D": 1.0, "F": 0.0
}

subjects = ["Math", "Science", "English", "History", "Computer"]

def check_login():
    if username.get() == "admin" and password.get() == "1234":
        login_window.destroy()
        open_main_window()
    else:
        messagebox.showerror("Login Failed", "Incorrect username or password!")

def open_main_window():
    global name_entry, roll_entry, marks_entries, result_label

    root = tk.Tk()
    root.title("Student Grade Calculator")
    root.geometry("500x600")
    root.config(bg="#eef2f3")

    tk.Label(root, text="🎓 Student Grade Calculator", font=("Arial", 18, "bold"), bg="#eef2f3").pack(pady=10)

    frame = tk.Frame(root, bg="#eef2f3")
    frame.pack(pady=10)

    # Student Info
    tk.Label(frame, text="Name:", font=("Arial", 12), bg="#eef2f3").grid(row=0, column=0, sticky="e")
    name_entry = tk.Entry(frame, width=30)
    name_entry.grid(row=0, column=1)

    tk.Label(frame, text="Roll No:", font=("Arial", 12), bg="#eef2f3").grid(row=1, column=0, sticky="e")
    roll_entry = tk.Entry(frame, width=30)
    roll_entry.grid(row=1, column=1)

    # Marks
    marks_entries = []
    for i, subject in enumerate(subjects):
        tk.Label(frame, text=f"{subject}:", font=("Arial", 12), bg="#eef2f3").grid(row=i+2, column=0, sticky="e")
        entry = tk.Entry(frame, width=10)
        entry.grid(row=i+2, column=1, sticky="w")
        marks_entries.append(entry)

    # Button
    tk.Button(root, text="Calculate & Download Report", font=("Arial", 12),
              bg="#007acc", fg="white", command=calculate_results).pack(pady=15)

    result_label = tk.Label(root, text="", bg="#eef2f3", font=("Arial", 12), justify="left")
    result_label.pack(pady=10)

    root.mainloop()

def calculate_results():
    name = name_entry.get()
    roll = roll_entry.get()

    if not name or not roll:
        messagebox.showwarning("Missing Info", "Please enter name and roll number.")
        return

    try:
        marks = []
        for entry in marks_entries:
            mark = float(entry.get())
            if not 0 <= mark <= 100:
                raise ValueError
            marks.append(mark)
    except ValueError:
        messagebox.showerror("Invalid Input", "Marks must be numbers between 0 and 100.")
        return

    total = sum(marks)
    percentage = total / len(subjects)

    # Grade logic
    if percentage >= 90:
        final_grade = "A+"
    elif percentage >= 80:
        final_grade = "A"
    elif percentage >= 70:
        final_grade = "B"
    elif percentage >= 60:
        final_grade = "C"
    elif percentage >= 50:
        final_grade = "D"
    else:
        final_grade = "F"

    subject_grades = []
    for mark in marks:
        if mark >= 90:
            subject_grades.append("A+")
        elif mark >= 80:
            subject_grades.append("A")
        elif mark >= 70:
            subject_grades.append("B")
        elif mark >= 60:
            subject_grades.append("C")
        elif mark >= 50:
            subject_grades.append("D")
        else:
            subject_grades.append("F")

    subject_gpas = [grade_to_gpa[g] for g in subject_grades]
    gpa = sum(subject_gpas) / len(subject_gpas)

    # Result Display
    result = f"Name: {name}\nRoll No: {roll}\n"
    for i in range(len(subjects)):
        result += f"{subjects[i]}: {marks[i]}/100 - Grade: {subject_grades[i]}\n"
    result += f"\nTotal: {total}/500"
    result += f"\nPercentage: {percentage:.2f}%"
    result += f"\nGPA: {gpa:.2f}"
    result += f"\nFinal Grade: {final_grade}"

    result_label.config(text=result)

    # PDF
    save_pdf(name, roll, marks, subject_grades, total, percentage, gpa, final_grade)

def save_pdf(name, roll, marks, grades, total, percent, gpa, final_grade):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, "Student Report Card", ln=True, align="C")
    pdf.cell(200, 10, f"Name: {name}", ln=True)
    pdf.cell(200, 10, f"Roll No: {roll}", ln=True)
    pdf.cell(200, 10, "-"*30, ln=True)

    for i in range(len(subjects)):
        pdf.cell(200, 10, f"{subjects[i]}: {marks[i]}/100 | Grade: {grades[i]}", ln=True)

    pdf.cell(200, 10, "-"*30, ln=True)
    pdf.cell(200, 10, f"Total: {total}/500", ln=True)
    pdf.cell(200, 10, f"Percentage: {percent:.2f}%", ln=True)
    pdf.cell(200, 10, f"GPA: {gpa:.2f}", ln=True)
    pdf.cell(200, 10, f"Final Grade: {final_grade}", ln=True)

    file_name = f"{name}_report.pdf"
    pdf.output(file_name)
    messagebox.showinfo("Report Saved", f"PDF saved as: {file_name}")

# ========== Login Window ==========
login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("300x200")
login_window.resizable(False, False)
login_window.config(bg="#f0f0f0")

tk.Label(login_window, text="Login", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)
tk.Label(login_window, text="Username:", bg="#f0f0f0").pack()
username = tk.Entry(login_window)
username.pack()

tk.Label(login_window, text="Password:", bg="#f0f0f0").pack()
password = tk.Entry(login_window, show="*")
password.pack()

tk.Button(login_window, text="Login", command=check_login, bg="#007acc", fg="white").pack(pady=10)

login_window.mainloop()
