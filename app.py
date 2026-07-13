from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

employees = []
projects = []
attendance = []


@app.route("/")
def home():
    return render_template("index.html")


# Add Employee
@app.route("/add_employee", methods=["POST"])
def add_employee():

    data = request.json

    employee = {
        "id": len(employees)+1,
        "name": data["name"],
        "role": data["role"],
        "department": data["department"]
    }

    employees.append(employee)

    return jsonify({
        "message":"Employee Added Successfully",
        "data":employees
    })


# Add Project
@app.route("/add_project", methods=["POST"])
def add_project():

    data=request.json

    project={
        "id":len(projects)+1,
        "name":data["name"],
        "team":data["team"]
    }

    projects.append(project)

    return jsonify({
        "message":"Project Created",
        "data":projects
    })


# Attendance
@app.route("/attendance",methods=["POST"])
def mark_attendance():

    data=request.json

    attendance.append(data)

    return jsonify({
        "message":"Attendance Marked"
    })


# Get All Data
@app.route("/data")
def get_data():

    return jsonify({
        "employees":employees,
        "projects":projects,
        "attendance":attendance
    })


if __name__=="__main__":
    app.run(debug=True)