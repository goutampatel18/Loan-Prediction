from flask import Flask, request,jsonify,render_template
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import pickle

application = Flask(__name__)
app = application

X_model = pickle.load(open("Models/model.pkl","rb"))
Sc = pickle.load(open("Models/scaler.pkl","rb"))

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/predictdata',methods=['GET','POST'])
def predict():
    if request.method=='POST':
        Married = float(request.form.get("married"))
        Dependents = float(request.form.get("dependents"))
        Education = float(request.form.get("education"))
        Credit_History = float(request.form.get("credit_history"))
        Income = float(request.form.get("income"))
        LoanAmt = float(request.form.get("loan_amount"))
        Cibil = float(request.form.get("cibil_score"))
        Area = float(request.form.get("area"))

        data_cat = np.array([[Married,Dependents,Education,Credit_History]])
        data_num = Sc.transform([[Income,LoanAmt,Cibil]])
        data = np.concatenate((data_cat,data_num),axis=1)

        results = X_model.predict(data)

        return render_template('home.html', results = results[0])
    
    else:
        return render_template('home.html')
    
if __name__ == '__main__':
    app.run()