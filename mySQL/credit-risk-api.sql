CREATE DATABASE credit_risk_db;
USE credit_risk_db;

CREATE TABLE IF NOT EXISTS prediction_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    person_age TINYINT UNSIGNED NOT NULL,
    person_income DECIMAL(15, 2) NOT NULL,
    loan_amnt DECIMAL(15, 2) NOT NULL,
    loan_intent VARCHAR(50) NOT NULL,
    decision VARCHAR(20) NOT NULL,
    probability DECIMAL(5, 4) NOT NULL, -- Örn: 0.8542
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

