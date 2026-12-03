from flask import Flask, render_template, request, send_from_directory
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        file = request.files["file"]
        file.save("uploads/" + file.filename)

    files = os.listdir("uploads")

    return render_template("index.html", files=files)


@app.route("/uploads/<filename>")
def view_file(filename):
    return send_from_directory("uploads", filename)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)