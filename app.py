from flask import Flask, request, jsonify, send_from_directory
import os

app = Flask(__name__)

# Pricing logic
def base_dynamic_price(base_price, user_segment, demand, platform):
    segment_factor = {
        "price_sensitive": 0.9,
        "loyal": 1.0,
        "premium": 1.1
    }.get(user_segment, 1.0)

    demand_factor = {
        "low": 0.95,
        "normal": 1.0,
        "high": 1.1
    }.get(demand, 1.0)

    platform_factor = 1.03 if platform.lower() == "ios" else 1.0
    return base_price * segment_factor * demand_factor * platform_factor

def enforce_fairness(android_price, ios_price, max_gap_percent):
    gap = abs(android_price - ios_price)
    avg = (android_price + ios_price) / 2
    gap_percent = (gap / avg) * 100

    if gap_percent > max_gap_percent:
        allowed_gap = avg * max_gap_percent / 100
        if ios_price > android_price:
            ios_price = android_price + allowed_gap
        else:
            android_price = ios_price + allowed_gap

    return round(android_price, 2), round(ios_price, 2)

# Route to serve HTML form
@app.route('/')
def index():
    return send_from_directory(os.getcwd(), 'gap.html')

# API endpoint for pricing
@app.route('/get_price', methods=['POST'])
def get_price():
    try:
        data = request.get_json(force=True)
        base_price = float(data["base_price"])
        user_segment = data["user_segment"]
        demand = data["demand"]
        max_gap = float(data["max_gap_percent"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid input. Required: base_price, user_segment, demand, max_gap_percent"}), 400

    android_price = base_dynamic_price(base_price, user_segment, demand, "android")
    ios_price = base_dynamic_price(base_price, user_segment, demand, "ios")
    android_price, ios_price = enforce_fairness(android_price, ios_price, max_gap)

    return jsonify({
        "android_price": android_price,
        "ios_price": ios_price
    })

# Run app
if __name__ == '__main__':
    app.run(debug=True)
