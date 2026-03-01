from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load dataset once when server starts
data = pd.read_csv("dataset.csv")
data.columns = data.columns.str.strip()

level_map = {
    "no": 0,
    "low": 1,
    "medium": 2,
    "high": 3
}

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        app_name = request.form["app_name"].strip().lower()
        result = data[data["AppName"].str.strip().str.lower() == app_name]

        if not result.empty:
            row = result.iloc[0]

            permission_score = (row["Privacy_Risk_Score"] / 10) * 3
            comment_score = level_map[str(row["Comment_Risk_Level"]).strip().lower()]
            policy_score = level_map[str(row["Policy_Risk_Factor"]).strip().lower()]

            final_score = (permission_score + comment_score + policy_score) / 3
            final_percentage = (final_score / 3) * 100

            if final_percentage <= 30:
                level = "Low"
                description = "This application requests limited sensitive permissions and shows minimal privacy concerns."
            elif final_percentage <= 60:
                level = "Medium"
                description = "This application collects moderate user data or includes tracking mechanisms."
            else:
                level = "High"
                description = "This application collects sensitive data and may share information with third parties."

            return render_template(
                "index.html",
                percentage=round(final_percentage, 2),
                level=level,
                description=description,
                app_name=row["AppName"]
            )

        else:
            return render_template("index.html", error="App not found")

    return render_template("index.html")


if __name__ == "__main__":
    if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)