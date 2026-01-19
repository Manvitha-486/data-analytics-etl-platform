from flask import Flask, jsonify
from etl import run_etl

app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify({"status": "running"})

@app.route("/process")
def process_data():
    data = run_etl("data/sample_data.csv")
    return jsonify(data.head(5).to_dict(orient="records"))

if __name__ == "__main__":
    app.run(debug=True)
