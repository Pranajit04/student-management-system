import os
from flask import Flask, request, redirect, render_template_string
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ["DATABASE_URL"]
db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    roll = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)

PAGE = """
<h1>Student Management System</h1>
<form method="post" action="/save">
  <input name="roll" placeholder="Roll no" maxlength="20" required>
  <input name="name" placeholder="Name" maxlength="100" required>
  <input name="course" placeholder="Course" maxlength="100" required>
  <button>Add / Update</button>
</form>
<table border="1" cellpadding="6">
  <tr><th>Roll</th><th>Name</th><th>Course</th><th></th></tr>
  {% for s in students %}
  <tr><td>{{s.roll}}</td><td>{{s.name}}</td><td>{{s.course}}</td>
    <td><form method="post" action="/delete/{{s.id}}"><button>Delete</button></form></td></tr>
  {% endfor %}
</table>
"""

@app.get("/")
def index():
    return render_template_string(PAGE, students=Student.query.order_by(Student.roll).all())

@app.post("/save")
def save():
    roll = request.form["roll"]
    s = Student.query.filter_by(roll=roll).first() or Student(roll=roll)
    s.name = request.form["name"]
    s.course = request.form["course"]
    db.session.add(s)
    db.session.commit()
    return redirect("/")

@app.post("/delete/<int:sid>")
def delete(sid):
    db.session.delete(db.get_or_404(Student, sid))
    db.session.commit()
    return redirect("/")

with app.app_context():
    db.create_all()
    db.engine.dispose()
