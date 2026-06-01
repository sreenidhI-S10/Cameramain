from flask import Flask, render_template, request, jsonify
from doctr.io import DocumentFile
from doctr.models import ocr_predictor

app = Flask(__name__)

# Load Doctr FAST model
model = ocr_predictor(
    det_arch="db_mobilenet_v3_large",
    reco_arch="crnn_mobilenet_v3_large",
    pretrained=True,
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan_image():
    file = request.files["image"]
    file.save("capture.jpg")

    # Doctr OCR
    doc = DocumentFile.from_images(["capture.jpg"])
    result = model(doc)
    text = result.render()

    return jsonify({"text": text})

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
