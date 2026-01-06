from flask import Flask, request
import pickle

app = Flask(__name__)

with open('classifier.pkl', 'rb') as f:
    model = pickle.load(f)


@app.route("/", methods=['GET'])
def home():
    return "<h1>Welcome to the Loan Application Service! V2</h1>"

@app.route("/predict", methods=['GET'])
def predict():
    
    return """I will make the prediction for you.<br>
    Please send a POST request with the required data.<br>
    Endpoint:
    http://127.0.0.1:5000/predict <br>
    Sample JSON
    data required:
    ```{
        "Gender": "Male",
        "Married": "No",
        "ApplicantIncome": 5000,
        "LoanAmount": 200,
        "CreditHistory": 1
    }```
    """


@app.route("/predict", methods=['POST'])
def make_prediction():
    loan_req = request.get_json()
    
    if loan_req['Gender'] == "Male":
        Gender = 0
    else:
        Gender = 1

    if loan_req['Married'] == "Unmarried":
        Married = 0
    else:
        Married = 1

    if loan_req['Credit_History'] == "Unclear Debts":
        Credit_History = 0
    else:
        Credit_History = 1

    ApplicantIncome = loan_req['ApplicantIncome']
    LoanAmount = loan_req['LoanAmount'] / 1000

    # Making predictions
    prediction = model.predict(
        [[Gender, Married, ApplicantIncome, LoanAmount, Credit_History]])

    if prediction == 0:
        pred = 'Rejected'
    else:
        pred = 'Approved'


    return {"loan_approval_status": pred}



@app.route("/carpredict", methods=['GET'])
def car_predict():
    return "I'll predict the eligibility for Car Loan prediction endpoint"



if __name__ == "__main__":
    app.run(debug=True)