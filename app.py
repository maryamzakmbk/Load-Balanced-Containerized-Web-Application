import os
import time
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

SERVER_ID = os.environ.get("SERVER_ID", "Server-1")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>COE 452 Cloud Application</title>
    <style>
        body {
            font-family: Arial;
            background: #f4f6f9;
            text-align: center;
            margin-top: 100px;
        }
        .container {
            background: white;
            padding: 30px;
            width: 450px;
            margin: auto;
            border-radius: 10px;
            box-shadow: 0 0 10px #ccc;
        }
        input, button {
            padding: 10px;
            margin: 10px;
        }
        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>COE 452 Cloud Application</h1>
    <p>Load Balancing and Fault Tolerance</p>

    <input type="number" id="number" value="12">
    <button onclick="calculate()">Calculate</button>

    <h3 id="result"></h3>
</div>

<script>
async function calculate() {
    const number = document.getElementById("number").value;
    const response = await fetch("/calculate?number=" + number);
    const data = await response.json();

    document.getElementById("result").innerHTML =
        "Result: " + data.result +
        "<br>Processed by: " + data.server +
        "<br>Processing time: " + data.processing_time_ms + " ms";
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "server": SERVER_ID
    })

@app.route("/calculate")
def calculate():
    try:
        number = int(request.args.get("number", "12"))
    except ValueError:
        return jsonify({"error": "Invalid number"}), 400

    if abs(number) > 1000000:
        return jsonify({"error": "Number too large"}), 400

    start = time.perf_counter()

    result = number * number

    work = int(os.environ.get("WORK_ITERATIONS", "100000"))
    work = max(0, min(work, 5000000))

    accumulator = 0
    for i in range(work):
        accumulator = (accumulator + i * i) % 1000000007

    elapsed = (time.perf_counter() - start) * 1000

    return jsonify({
        "number": number,
        "result": result,
        "server": SERVER_ID,
        "processing_time_ms": round(elapsed, 3)
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)