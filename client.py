import requests
import hashlib
import secrets

url = "http://127.0.0.1:5000/api/data"

previous_hash = "GENESIS"

payload = "Frugal Testing Assignment"
nonce = secrets.token_hex(8)

current_hash = hashlib.sha256(
    (previous_hash + payload + nonce).encode()
).hexdigest()

data = {
    "payload": payload,
    "nonce": nonce,
    "hash": current_hash
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())