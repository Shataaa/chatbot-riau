# =========================================================================
# app.py
# Flask API Chatbot Cerita Rakyat Riau
# =========================================================================

import os

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

from chatbot import chat

# =========================================================================
# INISIALISASI FLASK
# =========================================================================

app = Flask(__name__)

# Mengizinkan frontend mengakses API
CORS(app)

# =========================================================================
# HALAMAN LANDING
# =========================================================================

@app.route("/")
def landing():
    return render_template("landing.html")

# =========================================================================
# HALAMAN CHATBOT
# =========================================================================

@app.route("/chatbot")
def chatbot_page():
    return render_template("index.html")

# =========================================================================
# CHAT API
# =========================================================================

@app.route("/chat", methods=["POST"])
def chatbot_api():

    data = request.get_json()

    if not data or "query" not in data:
        return jsonify({
            "error": "Query tidak ditemukan"
        }), 400

    query = data["query"]

    hasil = chat(query)

    return jsonify({

        "query": query,

        "answer": hasil["answer"],

        "similarity_score": hasil["score"]

    })

# =========================================================================
# RUN SERVER
# =========================================================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 7860))

    app.run(
        host="0.0.0.0",
        port=port
    )