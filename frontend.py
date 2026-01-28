import streamlit as st
import requests

st.title("Kredi Onay Sorgulama")
st.write("Lütfen müşteri bilgilerini aşağıya girin:")

age = st.number_input("Yaş", value=25)
income = st.number_input("Yıllık Gelir", value=50000)
loan_amount = st.number_input("İstenen Kredi", value=10000)

home = st.selectbox("Ev Durumu", ["RENT", "OWN", "MORTGAGE"])
intent = st.selectbox("Kredi Nedeni", ["EDUCATION", "MEDICAL", "PERSONAL"])
grade = st.selectbox("Kredi Notu", ["A", "B", "C" , "D" , "E" , "F" , "G"]) 
default = st.selectbox("Borç Ödememe Geçmişi", ["Y", "N"])

emp_length = 5.0
int_rate = 11.0
cred_hist = 3
percent_income = loan_amount / income if income > 0 else 0

if st.button("Hesapla"):
    veri_paketi = {
        "person_age": age,
        "person_income": income,
        "person_home_ownership": home,
        "person_emp_length": emp_length,
        "loan_intent": intent,
        "loan_grade": grade,
        "loan_amnt": loan_amount,
        "loan_int_rate": int_rate,
        "cb_person_default_on_file": default,
        "cb_person_cred_hist_length": cred_hist,
        "loan_percent_income": percent_income
    }

    try:
        cevap = requests.post("http://127.0.0.1:8000/predict", json=veri_paketi, timeout=5)
        
        cevap.raise_for_status() 
        
        sonuc = cevap.json()
        st.subheader("Analiz Sonucu")
        
        if "APPROVED" in sonuc["decision"]:
            st.success(f"Tebrikler! Kredi Durumu: {sonuc['decision']}")
            st.info(f"Modelin Onay Güveni: {sonuc['probability']}")
        else:
            st.error(f"Maalesef: Kredi Durumu: {sonuc['decision']}")
            st.warning(f"Modelin Onay İhtimali Çok Düşük: {sonuc['probability']}")
            
    except requests.exceptions.ConnectionError:
        st.error("!!!hata   FastAPI sunucusu yani (backend) çalışmıyor.terminalden uvicorn'u başlat")
    except Exception as e:
        st.error(f"Beklenmedik bir hata oluştu: {e}")


if st.button("Eski Kayıtları Göster"):
    try:
        gecmis_cevap = requests.get("http://127.0.0.1:8000/history", timeout=5)
        gecmis_cevap.raise_for_status()
        
        veriler = gecmis_cevap.json()
        if veriler["data"]:
            st.table(veriler["data"])
        else:
            st.info("Henüz kayıtlı bir tahmin geçmişi bulunamadı.")
            
    except requests.exceptions.ConnectionError:
        st.error("Geçmiş veriler çekilemedi. Backend sunucusu kapalı görünüyor.")
    except Exception as e:
        st.error(f"Veri çekerken bir hata oluştu: {e}")