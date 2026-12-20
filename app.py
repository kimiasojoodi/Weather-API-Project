from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    temperature = None
    city = ""

    if request.method == "POST":
        city = request.form["city"]

        url = "https://geocoding-api.open-meteo.com/v1/search"
        params = {
            "name": city,
            "count": 1,
            "language": "en",
            "format": "json"
        }

        response = requests.get(url, params=params)
        data = response.json()

        if "results" in data:
            latitude = data["results"][0]["latitude"]
            longitude = data["results"][0]["longitude"]

            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m"
            }

            weather_response = requests.get(
                weather_url, params=weather_params
            )
            weather_data = weather_response.json()

            temperature = weather_data["current"]["temperature_2m"]

    return render_template(
        "index.html",
        temperature=temperature,
        city=city
    )

if __name__ == "__main__":
    app.run(debug=True)