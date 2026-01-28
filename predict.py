import joblib
import pandas as pd

model = joblib.load("model/kredi_risk_pipeline_v1.joblib")
new_customer = pd.DataFrame({
    'person_age': [25],
    'person_income': [30000],
    'person_home_ownership': ['RENT'],
    'person_emp_length': [2.0],
    'loan_intent': ['EDUCATION'],
    'loan_grade': ['B'],
    'loan_amnt': [5000],
    'loan_int_rate': [11.5],
    'cb_person_default_on_file': ['N'],
    'cb_person_cred_hist_length': [3],
    'loan_percent_income': [0.10]  
})

sonuc = model.predict(new_customer)
olasilik = model.predict_proba(new_customer)

#print(f"Kredi Onay Durumu: {'Onaylandı' if sonuc[0] == 0 else 'Reddedildi'}") 
#print(f"Onaylanma Olasılığı: %{olasilik[0][0] * 100:.2f}")

