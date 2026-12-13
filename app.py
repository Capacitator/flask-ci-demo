from flask import Flask, jsonify, request

app = Flask(__name__)


def moving_average(values, window):
    """Simple moving average; returns one value per full window."""
    if window <= 0:
        raise ValueError("window must be positive")
    return [sum(values[i:i + window]) / window for i in range(len(values) - window + 1)]


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/moving-average")
def ma():
    data = request.get_json(silent=True) or {}
    try:
        result = moving_average(data["values"], int(data.get("window", 3)))
    except (KeyError, TypeError, ValueError):
        return jsonify(error="send JSON like {\"values\": [1,2,3], \"window\": 2}"), 400
    return jsonify(result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
