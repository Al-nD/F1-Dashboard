from flask import Flask, request, jsonify
import fastf1
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  

fastf1.Cache.enable_cache('cache')

@app.route("/compare", methods=["GET"])
def compare_drivers():
    year = int(request.args.get("year", 2024))
    race = request.args.get("race", "Italian Grand Prix")
    driver1 = request.args.get("d1", "VER")
    driver2 = request.args.get("d2", "LEC")


    session = fastf1.get_session(year, race, "R")
    session.load()


    laps1 = session.laps.pick_driver(driver1).pick_quicklaps()
    laps2 = session.laps.pick_driver(driver2).pick_quicklaps()


    data = {
        "race": f"{race} {year}",
        "drivers": {
            driver1: {
                "laps": laps1["LapNumber"].tolist(),
                "times": laps1["LapTime"].dt.total_seconds().tolist(),
                "compounds": laps1["Compound"].tolist()
            },
            driver2: {
                "laps": laps2["LapNumber"].tolist(),
                "times": laps2["LapTime"].dt.total_seconds().tolist(),
                "compounds": laps2["Compound"].tolist()
            }
        }
    }

    return jsonify(data)


@app.route("/")
def index():
    return "Flask backend is running!"


if __name__ == "__main__":
    app.run(debug=True)
