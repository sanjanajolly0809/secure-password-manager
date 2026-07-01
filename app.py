from flask import Flask, render_template, request
import sqlite3
import bcrypt
from encryption import encrypt_password, decrypt_password
import secrets
import string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        hashed_password = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users(username, password_hash) VALUES (?, ?)",
                (username, hashed_password)
            )
            conn.commit()
            conn.close()
            return "User Registered Successfully! <br><br><a href='/login'>Go to Login</a>"

        except sqlite3.IntegrityError:
            conn.close()
            return "Username already exists! <br><br><a href='/'>Try Again</a>"

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password_hash FROM users WHERE username=?",
            (username,)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            stored_hash = user[0]

            if bcrypt.checkpw(password.encode(), stored_hash):
                return render_template("dashboard.html")

        return "Invalid Username or Password <br><br><a href='/login'>Try Again</a>"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/vault", methods=["GET", "POST"])
def vault():
    if request.method == "POST":
        website = request.form["website"]
        account_username = request.form["account_username"]
        password = request.form["password"]

        encrypted_password = encrypt_password(password)

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO credentials
            (website, account_username, encrypted_password)
            VALUES (?, ?, ?)
            """,
            (website, account_username, encrypted_password)
        )

        conn.commit()
        conn.close()

        return "Password Saved Successfully! <br><br><a href='/view'>View Passwords</a>"

    return render_template("vault.html", generated_password="")


@app.route("/generate")
def generate():
    characters = string.ascii_letters + string.digits + "!@#$%^&*"

    generated_password = "".join(
        secrets.choice(characters) for i in range(16)
    )

    return render_template(
        "vault.html",
        generated_password=generated_password
    )


@app.route("/view")
def view():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, website, account_username, encrypted_password FROM credentials"
    )

    rows = cursor.fetchall()
    conn.close()

    passwords = []

    for row in rows:
        passwords.append({
            "id": row[0],
            "website": row[1],
            "username": row[2],
            "password": decrypt_password(row[3])
        })

    return render_template("view_passwords.html", passwords=passwords)


@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM credentials WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return "Password Deleted Successfully! <br><br><a href='/view'>Back to Passwords</a>"


@app.route("/logout")
def logout():
    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)