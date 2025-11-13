from flask import Flask, request, jsonify
import whisper
import os

app = Flask(__name__)

# Load Whisper model
model = whisper.load_model("base")

@app.route("/")
def home():
    return "🔥 Whisper transcription API is running!"

@app.route("/transcribe", methods=["POST"])
def transcribe_audio():
    if "file" not in request.files:
        return jsonify({"error": "No audio file provided"}), 400

    audio_file = request.files["file"]
    file_path = os.path.join("uploads", audio_file.filename)
    os.makedirs("uploads", exist_ok=True)
    audio_file.save(file_path)

    result = model.transcribe(file_path)
    os.remove(file_path)

    return jsonify({"text": result["text"]})

if __name__ == "__main__":
    # Run the Flask app on port 10000
    app.run(host="0.0.0.0", port=10000)
