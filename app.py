"""
app.py
Aplikasi Web Flask untuk Pengamanan Pesan Teks Menggunakan
Modified Blowfish (Rotasi Bit Dinamis) & Steganografi Key-Based Random LSB.
Mendukung perbandingan dengan Blowfish Standar serta pembanding citra cover vs stego.
"""

from flask import Flask, jsonify, render_template, request

from crypto_operations import compare, decode, encode

app = Flask(__name__)


def _file_stream(name):
    uploaded = request.files.get(name)
    return uploaded.stream if uploaded else None


def _api_response(result):
    return jsonify(result), 200 if result["success"] else 400


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/encode", methods=["POST"])
def api_encode():
    return _api_response(encode(
        request.form.get("plaintext", ""),
        request.form.get("secret_key", ""),
        request.form.get("algorithm", "modified"),
        _file_stream("cover_image"),
    ))


@app.route("/api/decode", methods=["POST"])
def api_decode():
    return _api_response(decode(
        request.form.get("secret_key", ""),
        _file_stream("stego_image"),
    ))


@app.route("/api/compare", methods=["POST"])
def api_compare():
    return _api_response(compare(
        _file_stream("cover_image"),
        _file_stream("stego_image"),
    ))


if __name__ == "__main__":
    print("Server berjalan di http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
