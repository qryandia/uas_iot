from flask import Flask, render_template, redirect, url_for
import requests

app = Flask(__name__)

FIREBASE_URL = "https://pml1-f7063-default-rtdb.firebaseio.com/"

@app.route("/")
def index():
    res = requests.get(FIREBASE_URL + "sensor.json").json()
    return render_template("index.html", data=res)

@app.route("/kipas/on")
def kipas_on():
    requests.put(FIREBASE_URL + "kontrol/manual_kipas.json", json=True)
    return redirect(url_for("index"))

@app.route("/kipas/off")
def kipas_off():
    requests.put(FIREBASE_URL + "kontrol/manual_kipas.json", json=False)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
