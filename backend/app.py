from flask import Flask, request, jsonify
from flask_cors import CORS  # <-- Import CORS

app = Flask(__name__)
CORS(app)  # <-- Enable CORS so frontend can connect

# ---------------------------
# Add this route
# ---------------------------
@app.route("/get_medicine_info", methods=["POST"])
def get_medicine_info():
    data = request.get_json()
    medicine = data.get("medicine", "")
    # Example response
    return jsonify({
        "found": True,
        "merits": "Reduces fever",
        "demerits": "Can affect liver"
    })

# ---------------------------
# Run the backend
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)  # Runs on http://127.0.0.1:5000
