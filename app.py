from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Create database
conn = sqlite3.connect("waste.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
location TEXT,
waste TEXT,
status TEXT
)
""")

conn.commit()
conn.close()


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        name = request.form['name']
        location = request.form['location']
        waste = request.form['waste']

        conn = sqlite3.connect("waste.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO complaints(name,location,waste,status) VALUES(?,?,?,?)",
            (name, location, waste, "Pending")
        )

        conn.commit()
        conn.close()

        return "Complaint Submitted Successfully"

    return render_template("report.html")


@app.route('/admin')
def admin():
    conn = sqlite3.connect("waste.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints")
    data = cursor.fetchall()

    conn.close()

    return render_template("admin.html", data=data)


if __name__ == '__main__':
    app.run(debug=True)