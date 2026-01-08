from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/predict_churn', methods=['POST'])
def predict_churn():
    data = request.get_json()
    satisfaction = data.get('customerSatisfaction')
    complaints = data.get('complaintsFiled')
    balance = data.get('balance')

    # Validate input
    if satisfaction is None or complaints is None or balance is None:
        return jsonify({'error': 'Missing required fields'}), 400

    if satisfaction < 5 or complaints > 3 or balance < 0:
        return jsonify({'prediction': 'High chance of churn.'})
    return jsonify({'prediction': 'Low chance of churn.'})

@app.route('/predict_allowance', methods=['POST'])
def predict_allowance():
    data = request.get_json()
    score = data.get('creditScore')
    active = data.get('isActiveMember')
    balance = data.get('balance')
    salary = data.get('estimatedSalary')

    # Validate input
    if score is None or active is None or balance is None or salary is None:
        return jsonify({'error': 'Missing required fields'}), 400

    if score >= 700 and active and balance > 0 and salary > 30000:
        return jsonify({'prediction': 'Allowance Approved!'})
    return jsonify({'prediction': 'Allowance Not Approved.'})

@app.route('/predict_fraud', methods=['POST'])
def predict_fraud():
    data = request.get_json()
    amount = data.get('amount')
    merchant_risk_score = data.get('merchantRiskScore')

    # Validate input
    if amount is None or merchant_risk_score is None:
        return jsonify({'error': 'Missing required fields'}), 400

    if amount > 10000 or merchant_risk_score > 8:
        return jsonify({'prediction': 'Fraud Detected'})
    return jsonify({'prediction': 'Transaction Safe'})

if __name__ == '__main__':
    app.run(debug=True)