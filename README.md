# 🔐 Q2 API Automation – Replay Protection & Hash Chain Validation

## 📌 Project Overview

This project demonstrates a secure API automation system using Python and Flask. It implements replay attack prevention using stateful nonces and validates request integrity through a hash-chain mechanism.

---

## 🚀 Features

- Replay attack detection
- Stateful nonce validation
- Hash-chain verification
- REST API implementation using Flask
- Python client for automated API testing

---

## 🏗️ Architecture

```
Python Client
      │
      │ HTTP POST Request
      ▼
Flask API Server
      │
      ├── Validate Nonce
      ├── Validate Hash Chain
      └── Return Response
```

---

## 🛠️ Tech Stack

- Python 3.11
- Flask
- Requests
- SHA-256 Hashing

---

## 📂 Project Structure

```
Q2_API_AUTOMATION/
│── server.py
│── client.py
│── requirements.txt
│── README.md
```

---

## ▶️ Installation

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Server

```bash
python server.py
```

---

## ▶️ Run Client

```bash
python client.py
```

---

## ✅ Output

- Valid API request accepted
- Replay attack detected
- Invalid hash-chain request rejected

---

## 📚 Concepts Demonstrated

- API Security
- Replay Attack Prevention
- Stateful Nonces
- Hash Chain Validation
- Secure Request Processing

---

## 👩‍💻 Author

Harika