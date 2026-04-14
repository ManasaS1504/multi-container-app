from flask import Flask, request
import mysql.connector
import time

app = Flask(__name__)

# Wait for MySQL to be ready
while True:
    try:
        db = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="testdb"
        )
        print("Connected to DB!")
        break
    except:
        print("Waiting for DB...")
        time.sleep(3)

cursor = db.cursor()

@app.route("/")
def home():
    return '''
        <h2>Add User</h2>
        <form action="/add">
            <input name="name" placeholder="Enter name">
            <button type="submit">Add</button>
        </form>
    '''

@app.route("/")
def home():
    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()

    output = "<h1>User List</h1>"
    for row in data:
        output += f"<p>ID: {row[0]} | Name: {row[1]}</p>"

    return output