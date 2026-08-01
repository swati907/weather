import os
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "4ee35f4691b024362977736c95438205"

@app.route("/", methods=["GET","POST"])
def home():
    result = None
    if request.method == "POST":
        city = request.form["city"]
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()
        
        if response.status_code == 200:
            temp = data['main']["temp"]
            desc = data["weather"][0]["description"]
            result = f"{city}: {temp}C, {desc}"
        else:
            result = f"Error: {data.get('message', 'city not found')}"
    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)