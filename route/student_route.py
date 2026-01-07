from flask import Blueprint, jsonify, request, render_template
from controller.student_controller import (
    fetch_students,
    create_student,
    modify_student,
    remove_student
)

student_bp = Blueprint("student", __name__)

# ---------- UI ----------
@student_bp.route("/students-ui", methods=["GET", "POST"])
def students_ui():
    if request.method == "POST":
        student_id = request.form.get("id")

        if student_id:
            modify_student(student_id, {
                "name": request.form["name"],
                "email": request.form["email"]
            })
        else:
            create_student({
                "name": request.form["name"],
                "email": request.form["email"]
            })

    students = fetch_students()
    return render_template(
        "students.html",
        students=[{"id": s[0], "name": s[1], "email": s[2]} for s in students]
    )


# ---------- API ----------
@student_bp.route("/students/", methods=["GET"])
def get_students_api():
    students = fetch_students()
    return jsonify([
        {"id": s[0], "name": s[1], "email": s[2]} for s in students
    ])

@student_bp.route("/students/", methods=["POST"])
def add_student_api():
    data = request.json
    create_student(data)
    return jsonify({"message": "Student added successfully"}), 201

@student_bp.route("/students/<int:id>", methods=["PUT"])
def update_student_api(id):
    data = request.json
    modify_student(id, data)
    return jsonify({"message": "Student updated successfully"})

@student_bp.route("/students/<int:id>", methods=["DELETE"])
def delete_student_api(id):
    remove_student(id)
    return jsonify({"message": "Student deleted successfully"})
