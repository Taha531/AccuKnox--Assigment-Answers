import json
 
from flask import Flask, jsonify
 
app = Flask(__name__)
with open("scores.json", encoding="utf-8") as f:
    data = json.load(f) 
@app.get("/api/scores")
def scores():
    return jsonify(data)
print("serving http://localhost:8000/api/scores")
app.run(port=8000)
