from flask import Flask, request, jsonify
from services.weather_lookup import get_weather

app = Flask(__name__)

@app.route("/weather", methods=["GET"])
def weather_lookup():
    """Return current weather for the requested GPS coordinates."""

    latitude = request.args.get("latitude")
    longitude = request.args.get("longitude")

    if latitude is None or longitude is None:
        return jsonify({
            "error": "Both latitude and longitude are required"
        }), 400

    try:
        latitude = float(latitude)
        longitude = float(longitude)

    except ValueError:
        return jsonify({
            "error": "Latitude and longitude must be numeric"
        }), 400

    if not -90 <= latitude <= 90:
        return jsonify({"error": "Latitude must be between -90 and 90"}), 400

    if not -180 <= longitude <= 180:
        return jsonify({"error": "Longitude must be between -180 and 180"}), 400

    try:
        weather = get_weather(latitude, longitude)
        return jsonify(weather), 200

    except Exception:
        return jsonify({
            "error": "Unable to retrieve weather information"
        }), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002, debug=True)