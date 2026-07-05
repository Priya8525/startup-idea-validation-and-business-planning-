from flask import Flask, request, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Startup Idea Validation</title>
</head>
<body>
    <h2>Startup Idea Validation</h2>

    <form method="POST">
        Startup Name:<br>
        <input type="text" name="startup"><br><br>

        Target Audience:<br>
        <input type="text" name="audience"><br><br>

        <input type="submit" value="Validate">
    </form>

    {% if message %}
    <h3>{{ message }}</h3>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        startup = request.form["startup"]
        audience = request.form["audience"]
        message = f"{startup} for {audience} is a promising business idea."

    return render_template_string(html, message=message)

if __name__ == "__main__":
    app.run(debug=True)