import os
from dotenv import load_dotenv
import pymysql

load_dotenv()

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"), 
        database="credit_risk_db",
        cursorclass=pymysql.cursors.DictCursor 
    )

def save_prediction(df):

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = """
            INSERT INTO prediction_logs 
            (person_age, person_income, loan_amnt, loan_intent, decision, probability) 
            VALUES (%s, %s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                df['age'], df['income'], df['loan'], 
                df['intent'], df['decision'], df['prob']
            ))
        connection.commit()
    except Exception as e:
        print(f"SQL Kayıt Hatası: {e}")
    finally:
        connection.close()


def get_all_predictions():
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = "SELECT * FROM prediction_logs ORDER BY created_at DESC LIMIT 5"
            cursor.execute(sql)
            result = cursor.fetchall()
            return result
        
    except Exception as e:
        print(f"Veri çekme hatası: {e}")
        return []
    finally:
        connection.close()
