from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Student Grade Calculator</h2>
    <form action="/result" method="post">
        Student Name:<br>
        <input type="text" name="name"><br><br>

        Subject:<br>
        <input type="text" name="subject"><br><br>

        Marks:<br>
        <input type="number" name="marks"><br><br>

        <input type="submit" value="Calculate Grade">
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    subject = request.form["subject"]
    marks = int(request.form["marks"])

    if marks >= 90:
        grade = "A+"
    elif marks >= 75:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"

    return f"""
    <h2>Grade Result</h2>
    <p><b>Name:</b> {name}</p>
    <p><b>Subject:</b> {subject}</p>
    <p><b>Marks:</b> {marks}</p>
    <p><b>Grade:</b> {grade}</p>
    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(port=5001)
