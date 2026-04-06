from flask import Flask, render_template, request, redirect
import os
import socket

app = Flask(__name__)

# Get instance info for load balancing demo
INSTANCE_ID = os.environ.get("INSTANCE_ID", "1")
HOSTNAME    = socket.gethostname()

# In-memory storage
students = {}
student_id_counter = 1

def calculate_gpa(grades):
    if not grades:
        return 0.0
    return round(sum(grades) / len(grades), 2)

def get_grade_letter(gpa):
    if gpa >= 90: return "A", "grade-a"
    if gpa >= 80: return "B", "grade-b"
    if gpa >= 70: return "C", "grade-c"
    if gpa >= 60: return "D", "grade-d"
    return "F", "grade-f"

@app.route("/")
def index():
    student_list = []
    for sid, student in students.items():
        gpa = calculate_gpa(student["grades"])
        letter, css = get_grade_letter(gpa)
        student_list.append({
            "id":     sid,
            "name":   student["name"],
            "grades": student["grades"],
            "gpa":    gpa,
            "letter": letter,
            "css":    css
        })
    return render_template(
        "index.html",
        students=student_list,
        instance_id=INSTANCE_ID,
        hostname=HOSTNAME
    )

@app.route("/add", methods=["POST"])
def add_student():
    global student_id_counter
    name   = request.form.get("name")
    grades = request.form.get("grades", "")
    if name:
        grade_list = []
        for g in grades.split(","):
            g = g.strip()
            if g:
                try:
                    val = float(g)
                    if 0 <= val <= 100:
                        grade_list.append(val)
                except ValueError:
                    pass
        students[student_id_counter] = {
            "name":   name,
            "grades": grade_list
        }
        student_id_counter += 1
    return redirect("/")

@app.route("/update/<int:sid>", methods=["POST"])
def update_student(sid):
    if sid in students:
        grades = request.form.get("grades", "")
        grade_list = []
        for g in grades.split(","):
            g = g.strip()
            if g:
                try:
                    val = float(g)
                    if 0 <= val <= 100:
                        grade_list.append(val)
                except ValueError:
                    pass
        students[sid]["grades"] = grade_list
    return redirect("/")

@app.route("/delete/<int:sid>")
def delete_student(sid):
    if sid in students:
        del students[sid]
    return redirect("/")

@app.route("/health")
def health():
    return {
        "status":      "healthy",
        "instance_id": INSTANCE_ID,
        "hostname":    HOSTNAME,
        "students":    len(students)
    }, 200

@app.route("/instance")
def instance():
    return {
        "instance_id": INSTANCE_ID,
        "hostname":    HOSTNAME,
        "message":     f"Served by Flask instance {INSTANCE_ID}"
    }, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
