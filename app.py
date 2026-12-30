from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

notes = []


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        note = request.form.get("note", "").strip()
        if note:
            notes.append(note)
        # Redirect so that refreshing the page does not add the note again
        return redirect(url_for("index"))
    return render_template("home.html", notes=notes)


if __name__ == "__main__":
    app.run()
