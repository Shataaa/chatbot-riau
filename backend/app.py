# =========================================================================
# app.py
# Flask API Chatbot Cerita Rakyat Riau
# =========================================================================


from flask import Flask, request, jsonify
from flask_cors import CORS


from chatbot import chat



# =========================================================================
# INISIALISASI FLASK
# =========================================================================


app = Flask(__name__)


# mengizinkan frontend mengakses API

CORS(app)



# =========================================================================
# HOME TEST
# =========================================================================


@app.route("/", methods=["GET"])
def home():

    return jsonify({

        "status": "API Chatbot Cerita Rakyat Riau aktif"

    })



# =========================================================================
# CHAT ENDPOINT
# =========================================================================


@app.route("/chat", methods=["POST"])
def chatbot_api():


    data = request.get_json()



    if not data or "query" not in data:


        return jsonify({

            "error": "Query tidak ditemukan"

        }),400



    query = data["query"]



    hasil = chat(
        query
    )



    return jsonify({

        "query": query,

        "answer": hasil["answer"],

        "similarity_score": hasil["score"]

    })



# =========================================================================
# RUN SERVER
# =========================================================================


if __name__ == "__main__":


    app.run(

        host="0.0.0.0",

        port=5000,

        debug=True

    )