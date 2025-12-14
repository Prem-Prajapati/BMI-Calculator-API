from flask import Flask, request, jsonify

app = Flask(__name__)

# Helper function to categorize the BMI result
def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obesity"

@app.route('/calculate_bmi', methods=['POST'])
def calculate_bmi():
    """
    API endpoint to calculate BMI based on weight and height provided in the request body.
    """
    # 1. Get the JSON data from the request body
    data = request.get_json()

    # 2. Input Validation (Crucial for any API)
    if not data or 'weight_kg' not in data or 'height_m' not in data:
        return jsonify({
            "error": "Missing required parameters.",
            "expected_format": {"weight_kg": 70, "height_m": 1.75}
        }), 400  # 400 Bad Request

    try:
        weight_kg = float(data['weight_kg'])
        height_m = float(data['height_m'])
    except ValueError:
        return jsonify({"error": "Weight and height must be valid numbers."}), 400

    # Ensure height is not zero to prevent division by zero
    if height_m <= 0:
        return jsonify({"error": "Height must be a positive value."}), 400

    # 3. Calculation
    # Calculate BMI: weight / (height * height)
    bmi = weight_kg / (height_m ** 2)
    
    # Round the result for clean output
    bmi_rounded = round(bmi, 2)
    
    # Get the category
    category = get_bmi_category(bmi_rounded)

    # 4. Return the result as a JSON object
    return jsonify({
        "status": "success",
        "weight_kg": weight_kg,
        "height_m": height_m,
        "bmi_value": bmi_rounded,
        "category": category
    })

if __name__ == '__main__':
    # Run the application on localhost:5000
    app.run(debug=True)