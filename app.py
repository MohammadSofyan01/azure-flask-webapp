from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Build Flask Web Application", "status": "Completed"},
    {"id": 2, "title": "Push Source Code to GitHub", "status": "In Progress"},
    {"id": 3, "title": "Deploy via Azure App Service CI/CD", "status": "Pending"},
]


@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)


@app.route("/tasks", methods=["GET", "POST"])
def manage_tasks():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            new_id = max([t["id"] for t in tasks], default=0) + 1
            tasks.append({"id": new_id, "title": title, "status": "Pending"})
        return redirect(url_for("manage_tasks"))
    return render_template("tasks.html", tasks=tasks)


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)