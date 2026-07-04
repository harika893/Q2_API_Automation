from flask import Flask, request, jsonify
import hashlib
import secrets

app = Flask(__name__)

used_nonces = set()
previous_hash = "GENESIS"

@app.route("/api/data", methods=["POST"])
def api_data():
    global previous_hash

    data = request.json

    nonce = data.get("nonce")
    payload = data.get("payload")
    received_hash = data.get("hash")

    if nonce in used_nonces:
        return jsonify({
            "status": "failed",
            "message": "Replay attack detected"
        }), 400

    expected_hash = hashlib.sha256(
        (previous_hash + payload + nonce).encode()
    ).hexdigest()

    if received_hash != expected_hash:
        return jsonify({
            "status": "failed",
            "message": "Invalid hash chain"
        }), 400

    used_nonces.add(nonce)
    previous_hash = expected_hash

    return jsonify({
        "status": "success",
        "message": "Request accepted",
        "current_hash": previous_hash
    })


if __name__ == "__main__":
    app.run(debug=True)