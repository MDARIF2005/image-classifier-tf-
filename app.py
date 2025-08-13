from flask import Flask, request, render_template
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model("image_model.h5")
class_names = np.load("class_names.npy")

app = Flask(__name__)

def predict_image(img_path):
    img = Image.open(img_path).resize((32, 32))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)  
    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])
    return class_names[np.argmax(score)], 100 * np.max(score)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        file_path = "static/img/" + file.filename
        file.save(file_path)
        label, confidence = predict_image(file_path)
        return render_template("index.html", label=label, confidence=confidence, image=file_path)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
