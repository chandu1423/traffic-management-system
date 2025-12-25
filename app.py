from flask import Flask, render_template
import csv
import random

app = Flask(__name__)

def analyze_traffic():
    results = []
    try:
        with open("traffic_dataset.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                b, c, bu, t = int(row["bikes"]), int(row["cars"]), int(row["buses"]), int(row["trucks"])
                score = b*1 + c*2 + bu*4 + t*4
                
                if score <= 50: density, green = "Low", 20
                elif score <= 100: density, green = "Medium", 40
                else: density, green = "High", 60

                results.append({
                    "district": row["district"], "junction": row["junction"],
                    "bikes": b, "cars": c, "buses": bu, "trucks": t,
                    "score": score, "density": density, "green_time": green
                })
    except FileNotFoundError:
        pass
    return results

@app.route("/")
def home(): return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    data = analyze_traffic()
    return render_template("dashboard.html", traffic_data=data)

@app.route("/about")
def about(): return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)