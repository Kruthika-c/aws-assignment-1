from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

db = pymysql.connect(
    host="db-assign.cno4socis2ag.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="Admin@12345",
    database="companydb"
)

@app.route("/")
def home():
    cursor = db.cursor()
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()
    return render_template("index.html", employees=data)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        dept = request.form["department"]

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO employees(name, department) VALUES(%s,%s)",
            (name, dept)
        )
        db.commit()

    return render_template("add.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)