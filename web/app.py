from flask import Flask, render_template, request
from backend.checker import check_package
from backend.simulator import run_simulation

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    if request.method == "POST":
        file = request.files["zipfile"]
        file.save("upload.zip")
        report = check_package("upload.zip")
    return render_template("index.html", report=report)

@app.route("/simulate")
def simulate():
    run_simulation()
    return "Simulation started (Gazebo)"

app.run(debug=True)
