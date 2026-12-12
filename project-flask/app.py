"""
My Buildathon 2 project (Flask)
TODO: change this line to your project name

Run (terminal inside the project-flask folder):
    python app.py
Then open http://127.0.0.1:8000   (Ctrl+C to stop)

This boilerplate already works: a home page with a form that adds items to a list,
plus an About page. Replace the example parts with YOUR idea.

Folders:
    templates/   your HTML pages (base.html = the shared layout)
    static/      your CSS (and images)
"""
from datetime import datetime
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# In-memory storage for guestbook messages
entries = [
    {
        "id": 1,
        "name": "Sharvesh",
        "message": "Welcome to the Session 2 Guestbook!",
        "timestamp": "Just now",
    }
]


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()

        if name and message:
            entries.insert(
                0,
                {
                    "id": len(entries) + 1,
                    "name": name,
                    "message": message,
                    "timestamp": datetime.now().strftime("%I:%M %p · %b %d"),
                },
            )
        return redirect(url_for("index"))

    return render_template("index.html", entries=entries)


@app.route("/delete/<int:entry_id>", methods=["POST"])
def delete_entry(entry_id):
    global entries
    entries = [e for e in entries if e["id"] != entry_id]
    return redirect(url_for("index"))


@app.route("/about")
def about():
    return """
    <div style="font-family: system-ui, sans-serif; max-width: 600px; margin: 40px auto; padding: 20px;">
        <h1>About This Guestbook</h1>
        <p>Built with Python & Flask in Session 2 (request → route → response).</p>
        <a href="/">← Back to Guestbook</a>
    </div>
    """


if __name__ == "__main__":
    app.run(debug=True, port=8000)