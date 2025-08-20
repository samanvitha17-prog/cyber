from flask import Flask, render_template, request

app = Flask(__name__)

# Fake user data (for demo only)
USERNAME = "admin"
PASSWORD = "1234"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    if username == USERNAME and password == PASSWORD:
        return f"✅ Welcome {username}!"
    return "❌ Invalid username or password"

if __name__ == "__main__":
    app.run(debug=True)
