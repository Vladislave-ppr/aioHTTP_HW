from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

ads = []
next_id = 1

@app.route('/ads', methods=['POST'])
def create_ad():
    global next_id
    data = request.get_json()
    ad = {
        "id": next_id,
        "title": data.get("title"),
        "description": data.get("description"),
        "created_at": datetime.utcnow().isoformat(),
        "owner": data.get("owner")
    }
    ads.append(ad)
    next_id += 1
    return jsonify(ad), 201

@app.route('/ads/<int:ad_id>', methods=['GET'])
def get_ad(ad_id):
    ad = next((a for a in ads if a["id"] == ad_id), None)
    if not ad:
        return jsonify({"error": "Ad not found"}), 404
    return jsonify(ad)

@app.route('/ads/<int:ad_id>', methods=['DELETE'])
def delete_ad(ad_id):
    global ads
    ad = next((a for a in ads if a["id"] == ad_id), None)
    if not ad:
        return jsonify({"error": "Ad not found"}), 404
    ads = [a for a in ads if a["id"] != ad_id]
    return jsonify({"message": f"Ad {ad_id} deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True)
