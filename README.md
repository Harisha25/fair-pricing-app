# Fair Pricing App

A Flask-based web application that demonstrates dynamic pricing logic for mobile platforms (Android and iOS), while enforcing fairness constraints between the two.

#Project Description

Apps like Blinkit, Zomato, etc., often vary prices based on platform, user segment, and demand. This project bridges unfair price gaps by:

- Applying segment-based multipliers
- Considering platform differences (e.g., iOS tax)
- Capping maximum price difference between Android and iOS

#Features

- JSON API to calculate prices dynamically
- Enforces maximum allowed price gap %
- Simple HTML UI to test pricing

#How It Works
The app has two main routes:

/ – This route serves the HTML form (gap.html) where users can input the data for price calculation.
/get_price – This is a POST API endpoint that calculates and returns Android and iOS prices based on the following inputs:
base_price: The starting price of the product.
user_segment: Can be one of the following – price_sensitive, loyal, or premium.
demand: Represents current demand, which can be low, normal, or high.
max_gap_percent: The maximum allowed percentage difference between Android and iOS prices to maintain fairness.


#Folder Structure
fair-pricing-app/
├── app.py # Main Flask application
├── gap.html # Frontend form to test pricing
├── README.md # Project info

