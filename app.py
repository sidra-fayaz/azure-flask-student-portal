from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/students")
def students():
    student_list = [
        {"name": "Ali", "department": "Software Engineering"},
        {"name": "Sara", "department": "Computer Science"},
        {"name": "Ahmed", "department": "Information Technology"}
    ]

    return render_template("students.html", students=student_list)


if __name__ == "__main__":
    app.run(debug=True)