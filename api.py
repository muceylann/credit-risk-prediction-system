from fastapi import FastAPI , HTTPException
from pydantic import BaseModel , Field
import pandas as pd
import joblib
from enum import Enum
from database import save_prediction
from database import get_all_predictions


app = FastAPI(title="Credit Risk Prediction API")
model = joblib.load("model/kredi_risk_pipeline_v1.joblib")


class Person_home_ownership(str , Enum):
    rent = 'RENT'
    own = 'OWN'
    mortgage = 'MORTGAGE'
    other = 'OTHER'

class LoanIntent(str, Enum):
    education = "EDUCATION"
    medical = "MEDICAL"
    personal = "PERSONAL"
    venture = "VENTURE"
    home_improvement = "HOMEIMPROVEMENT"
    debtconsolidation = 'DEBTCONSOLIDATION'

class LoanGrade(str , Enum):
    A = 'A'
    B = 'B'
    C = 'C'
    D = 'D'
    E = 'E'
    F = 'F'
    G = 'G'

class Cb_person_default_on_file(str , Enum):
    Y = 'Y'
    N = 'N'

class Customer(BaseModel):
    person_age: int = Field(ge=0 , le=100 , title='yas aralığı hatası')
    person_income: float = Field(ge=0, description="Gelir negatif olamaz.")
    person_home_ownership: Person_home_ownership
    person_emp_length: float
    loan_intent: LoanIntent
    loan_grade: LoanGrade
    loan_amnt: float = Field(gt=0, description="Kredi miktarı 0'dan büyük olmalı.")
    loan_int_rate: float
    cb_person_default_on_file: Cb_person_default_on_file
    cb_person_cred_hist_length: int
    loan_percent_income: float = Field(ge=0, le=1, description="Kredi/Gelir oranı 0 ile 1 arasında olmalı.")


@app.get("/history")
def get_history():
    history = get_all_predictions()
    
    return {
        "total_records": len(history),
        "data": history
    }


@app.post("/predict")
def predict_credit_risk(customer: Customer):

    df = pd.DataFrame([customer.dict()])
    prob = model.predict_proba(df)[0][0]
    readable_prob = round(float(prob) * 100, 2)
    decision = "APPROVED" if prob >= 0.70 else "REJECTED"

    save_prediction({
        "age": customer.person_age,
        "income": customer.person_income,
        "loan": customer.loan_amnt,
        "intent": customer.loan_intent,
        "decision": decision,
        "prob": prob
    })

    return {
        "decision": decision, 
        "probability": f"%{readable_prob}" 
    }



