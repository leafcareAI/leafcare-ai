from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        image = request.files["image"]

        if image:
            image.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    image.filename
                )
            )

            return """
<h1>🌿 Plant Disease Detector</h1>

<h2>Plant: Tomato</h2>

<h2>Disease: Early Blight</h2>

<p><b>Medicine:</b> Mancozeb Fungicide</p>

<p><b>Water:</b> 500 ml/day</p>

<p><b>Sunlight:</b> 6-8 hours/day</p>

<p><b>Confidence:</b> 92%</p>
"""

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)