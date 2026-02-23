from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__)
model = tf.keras.models.load_model("model.h5")

def prepare_image(image):
    image = image.resize((224,224))
    image = np.array(image)/255.0
    image = np.expand_dims(image, axis=0)
    return image

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/upload")
def upload():
    return render_template("upload.html")


@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["file"]

    filepath = "static/upload.jpg"
    file.save(filepath)

    image = Image.open(filepath).convert("RGB")
    processed_image = prepare_image(image)

    prediction = model.predict(processed_image)[0][0]
    confidence = round(float(prediction)*100,2)

    if prediction > 0.5:
        result = "Diabetic Retinopathy Detected"
        status_class = "red"
    else:
        result = "No Diabetic Retinopathy"
        status_class = "green"
        confidence = 100 - confidence

    return render_template("result.html",
                           prediction=result,
                           confidence=confidence,
                           image_path=filepath,
                           status_class=status_class)
if __name__ == "__main__":
    app.run(debug=True)