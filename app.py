from flask import Flask, render_template, request, jsonify
import csv
import os
from datetime import datetime

app = Flask(__name__)

CSV_FILE = "bmi_data.csv"

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Weight", "Height", "BMI", "Category"])


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():

    data = request.get_json()

    try:
        weight = float(data["weight"])
        height = float(data["height"])

        if weight <= 0 or height <= 0:
            return jsonify({"error": "Enter valid values"})

        bmi = weight / (height * height)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal Weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        bmi = round(bmi, 2)

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                datetime.now().strftime("%d-%m-%Y %H:%M"),
                weight,
                height,
                bmi,
                category
            ])

        return jsonify({
            "bmi": bmi,
            "category": category
        })

    except:
        return jsonify({"error": "Invalid Input"})


@app.route("/history")
def history():

    records = []

    with open(CSV_FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            records.append(row)

    return jsonify(records)


if __name__ == "__main__":
    app.run(debug=True)