import random
import time
import sqlite3
import numpy as np
import joblib

# ---------------------------------------------------
# LOAD MODEL
# ---------------------------------------------------

model = joblib.load(
    "model/fraud_model.pkl"
)

scaler = joblib.load(
    "model/scaler.pkl"
)

# ---------------------------------------------------
# DATABASE CONNECTION
# ---------------------------------------------------

conn = sqlite3.connect(
    "fraud_system.db",
    check_same_thread=False
)

cursor = conn.cursor()

# ---------------------------------------------------
# GENERATE RANDOM TRANSACTION
# ---------------------------------------------------

def generate_transaction():

    # Random transaction features
    features = np.random.normal(
        0,
        1,
        28
    )

    # Random transaction amount
    amount = round(
        random.uniform(10, 5000),
        2
    )

    # Random transaction time
    transaction_time = random.randint(
        1,
        200000
    )

    # Create input data
    data = np.array(
        [[transaction_time] +
         list(features) +
         [amount]]
    )

    # Scale data
    scaled_data = scaler.transform(
        data
    )

    # Predict fraud
    prediction = model.predict(
        scaled_data
    )[0]

    # Fraud probability
    probability = model.predict_proba(
        scaled_data
    )[0][1]

    return (
        prediction,
        probability,
        amount
    )

# ---------------------------------------------------
# START LIVE SIMULATION
# ---------------------------------------------------

def start_simulation():

    print(
        "🚀 Live Fraud Transaction Simulator Started..."
    )

    while True:

        prediction, probability, amount = generate_transaction()

        # ---------------------------------------------------
        # SAVE PREDICTION
        # ---------------------------------------------------

        cursor.execute(
            """
            INSERT INTO predictions
            (username, prediction, probability, amount)
            VALUES (?, ?, ?, ?)
            """,
            (
                "LIVE_SYSTEM",
                str(prediction),
                float(probability),
                float(amount)
            )
        )

        conn.commit()

        # ---------------------------------------------------
        # FRAUD ALERT
        # ---------------------------------------------------

        if probability > 0.80:

            # Save Fraud Alert
            cursor.execute(
                """
                INSERT INTO fraud_alerts
                (username, probability, alert_message)
                VALUES (?, ?, ?)
                """,
                (
                    "LIVE_SYSTEM",
                    float(probability),
                    "🚨 Live Fraud Alert Triggered"
                )
            )

            conn.commit()

            # ---------------------------------------------------
            # CREATE FRAUD CASE
            # ---------------------------------------------------

            cursor.execute(
                """
                INSERT INTO fraud_cases
                (username, probability, amount, priority)
                VALUES (?, ?, ?, ?)
                """,
                (
                    "LIVE_SYSTEM",
                    float(probability),
                    float(amount),
                    (
                        "High"
                        if probability > 0.90
                        else "Medium"
                    )
                )
            )

            conn.commit()

            # ---------------------------------------------------
            # ADMIN NOTIFICATION
            # ---------------------------------------------------

            cursor.execute(
                """
                INSERT INTO notifications
                (username, message, type)
                VALUES (?, ?, ?)
                """,
                (
                    "admin",
                    f"🚨 Live Fraud Alert | Probability: {probability:.2%}",
                    "Live Fraud"
                )
            )

            conn.commit()

            print(
                f"🚨 FRAUD ALERT | "
                f"Probability: {probability:.2%}"
            )

        else:

            print(
                f"✅ Legitimate Transaction | "
                f"Probability: {probability:.2%}"
            )

        # ---------------------------------------------------
        # WAIT BEFORE NEXT TRANSACTION
        # ---------------------------------------------------

        time.sleep(3)