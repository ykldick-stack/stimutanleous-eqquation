from flask import Flask, request, jsonify
from flask_cors import CORS # Important for Wix to talk to Render
import cv2
import numpy as np
import base64

app = Flask(__name__)
CORS(app) # This allows Wix to bypass security blocks

@app.route('/')
def home():
    return "Math Logic-Narrator API is Online"

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    # Logic to process image and return SOLO level goes here...
    return jsonify({"solo_level": 3, "message": "Success"})

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)