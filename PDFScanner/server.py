import scan
import pandas as pd
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

df = scan.scan_pdf()


# Route to get info for a specific station
@app.route("/station/<station_no>", methods=["GET"])
def get_station(station_no):
    if int(station_no) in df.index:
        rows = df.loc[int(station_no)]
        if isinstance(rows, pd.Series):
            # Single row → convert to dict
            return jsonify([rows.to_dict()])
        else:
            # Multiple rows → convert all to list of dicts
            return jsonify(rows.to_dict(orient="records"))
    else:
        return jsonify({"error": "Station not found"}), 404


# Optional: Route to get all stations
@app.route("/stations", methods=["GET"])
def get_all_stations():
    return jsonify(df.to_dict(orient="index"))


if __name__ == "__main__":
    app.run(debug=True)
