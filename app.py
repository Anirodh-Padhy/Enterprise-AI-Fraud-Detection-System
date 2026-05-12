# =========================================================
# ENTERPRISE FRAUD DETECTION SYSTEM
# FULL UPDATED app.py
# =========================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib

from streamlit_autorefresh import st_autorefresh

from src.database import conn, cursor
from src.auth import register_user, login_user
from src.email_alert import send_email_alert
from src.pdf_report import generate_pdf
from tensorflow.keras.models import load_model
# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Enterprise Fraud Detection System",
    page_icon="🛡️",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: white;
}

h1,h2,h3,h4,h5,h6 {
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

div[data-baseweb="input"] > div {
    background-color: #1E293B;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# LOAD MODEL
# =========================================================

# =====================================================
# LOAD AI MODELS
# =====================================================

xgb_model = joblib.load(
    "model/xgb_model.pkl"
)

rf_model = joblib.load(
    "model/rf_model.pkl"
)

iso_model = joblib.load(
    "model/iso_model.pkl"
)

dl_model = load_model(
    "model/dl_model.h5"
)

scaler = joblib.load(
    "model/scaler.pkl"
)

# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "role" not in st.session_state:
    st.session_state.role = ""

# =========================================================
# LOGIN / REGISTER
# =========================================================

if not st.session_state.logged_in:

    st.title("🛡️ Enterprise Fraud Detection System")

    st.markdown(
        "### AI-Powered Fraud Analytics Platform"
    )

    auth_menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Register"]
    )

    # =====================================================
    # LOGIN
    # =====================================================

    if auth_menu == "Login":

        st.subheader("🔐 Login")

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login_user(
                username,
                password
            )

            if user == "blocked":

                st.error(
                    "❌ Account Blocked"
                )

            elif user:

                st.session_state.logged_in = True
                st.session_state.username = user["username"]
                st.session_state.role = user["role"]

                st.success(
                    "✅ Login Successful"
                )

                st.rerun()

            else:

                st.error(
                    "❌ Invalid Credentials"
                )

    # =====================================================
    # REGISTER
    # =====================================================

    elif auth_menu == "Register":

        st.subheader("📝 Create Account")

        new_user = st.text_input(
            "Create Username"
        )

        new_password = st.text_input(
            "Create Password",
            type="password"
        )

        if st.button("Register"):

            success = register_user(
                new_user,
                new_password
            )

            if success:

                st.success(
                    "✅ Account Created Successfully"
                )

            else:

                st.error(
                    "❌ Username Already Exists"
                )

# =========================================================
# MAIN APPLICATION
# =========================================================

else:

    st.sidebar.success(
        f"Welcome {st.session_state.username}"
    )

    st.sidebar.info(
        f"Role: {st.session_state.role.upper()}"
    )

    # =====================================================
    # NOTIFICATION COUNT
    # =====================================================

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM notifications
        WHERE username=?
        AND is_read=0
        """,
        (
            st.session_state.username,
        )
    )

    unread_notifications = cursor.fetchone()[0]

    st.sidebar.info(
        f"🔔 Notifications: {unread_notifications}"
    )

    # =====================================================
    # ROLE-BASED MENUS
    # =====================================================

    if st.session_state.role == "admin":

        menu = st.sidebar.radio(
            "Navigation",
            [
                "Dashboard",
                "Notifications",
                "Single Prediction",
                "Batch Prediction",
                "Prediction History",
                "Analytics",
                "Live Monitoring",
                "User Management",
                "Fraud Case Management",
                "Admin Dashboard",
                "Logout"
            ]
        )

    elif st.session_state.role == "analyst":

        menu = st.sidebar.radio(
            "Navigation",
            [
                "Dashboard",
                "Notifications",
                "Assigned Cases",
                "Analyst Analytics",
                "Logout"
            ]
        )

    else:

        menu = st.sidebar.radio(
            "Navigation",
            [
                "Dashboard",
                "Notifications",
                "Single Prediction",
                "Batch Prediction",
                "Prediction History",
                "Analytics",
                "Logout"
            ]
        )

    # =====================================================
    # DASHBOARD
    # =====================================================

    if menu == "Dashboard":

        st.title("📊 Enterprise Dashboard")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Transactions", "284K")

        with col2:
            st.metric("Fraud Cases", "492")

        with col3:
            st.metric("Model Accuracy", "99.9%")

        with col4:
            st.metric("Risk Reduction", "87%")

        st.markdown("---")

        df = pd.read_csv(
            "data/creditcard.csv"
        )

        fraud_counts = df["Class"].value_counts()

        col1, col2 = st.columns(2)

        with col1:

            fig1 = px.pie(
                values=fraud_counts.values,
                names=["Legitimate", "Fraud"],
                title="Fraud Distribution"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        with col2:

            fig2 = px.histogram(
                df,
                x="Amount",
                color="Class",
                title="Transaction Distribution"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )
    # ---------------------------------------------------
    # AI INSIGHTS ENGINE
    # ---------------------------------------------------

    elif menu == "AI Insights":

        st.title("🧠 AI Insights & Recommendation Engine")
        
        st.subheader("🤖 Ensemble AI Models")

        models_df = pd.DataFrame({

            "Model": [
                "XGBoost",
                "Random Forest",
                "Deep Learning",
                "Isolation Forest"
            ],

            "Status": [
                "Active",
                "Active",
                "Active",
                "Active"
            ]
        })

        st.dataframe(
            models_df,
            use_container_width=True
        )

        st.markdown(
            "### Intelligent Fraud Analysis System"
        )

        # ---------------------------------------------------
        # LOAD DATA
        # ---------------------------------------------------

        cursor.execute(
            """
            SELECT *
            FROM predictions
            """
        )

        predictions = cursor.fetchall()

        if predictions:

            df = pd.DataFrame(
                predictions,
                columns=[
                    "ID",
                    "Username",
                    "Prediction",
                    "Probability",
                    "Amount",
                    "Timestamp"
                ]
            )

            # ---------------------------------------------------
            # HIGH RISK USERS
            # ---------------------------------------------------

            st.subheader("🚨 High Risk Users")

            high_risk_users = df[
                df["Probability"] > 0.80
            ]

            risk_summary = (
                high_risk_users
                .groupby("Username")
                .size()
                .reset_index(name="Fraud_Count")
                .sort_values(
                    by="Fraud_Count",
                    ascending=False
                )
            )

            if not risk_summary.empty:

                st.dataframe(
                    risk_summary,
                    use_container_width=True
                )

            else:

                st.info(
                    "No High Risk Users Detected"
                )

            st.markdown("---")

            # ---------------------------------------------------
            # AI RECOMMENDATIONS
            # ---------------------------------------------------

            st.subheader("🤖 AI Recommendations")

            recommendations = []

            total_fraud = len(
                df[df["Prediction"] == "1"]
            )

            total_transactions = len(df)

            fraud_rate = 0

            if total_transactions > 0:

                fraud_rate = (
                    total_fraud /
                    total_transactions
                ) * 100

            # Fraud Rate Insight
            if fraud_rate > 20:

                recommendations.append(
                    "🚨 High Fraud Activity Detected. Increase Monitoring."
                )

            elif fraud_rate > 10:

                recommendations.append(
                    "⚠️ Moderate Fraud Activity Observed."
                )

            else:

                recommendations.append(
                    "✅ Fraud Levels Currently Stable."
                )

        # High Risk Users
            if len(risk_summary) > 5:

                recommendations.append(
                    "🕵️ Multiple High-Risk Users Detected."
                )

            # Large Transactions
            large_transactions = df[
                df["Amount"] > 3000
            ]

            if len(large_transactions) > 0:

                recommendations.append(
                    "💰 Large Transactions Require Additional Verification."
                )

            # Fraud Probability Trend
            avg_probability = df[
                "Probability"
            ].mean()

            if avg_probability > 0.50:

                recommendations.append(
                    "📈 Average Fraud Probability Increasing."
                )

            # Display Recommendations
            for rec in recommendations:

                st.warning(rec)

            st.markdown("---")

            # ---------------------------------------------------
            # FRAUD ANALYTICS
            # ---------------------------------------------------

            st.subheader("📊 Fraud Intelligence Analytics")

            col1, col2 = st.columns(2)

            with col1:

                fig1 = px.histogram(
                    df,
                    x="Probability",
                    title="Fraud Probability Distribution"
                )

                st.plotly_chart(
                    fig1,
                    use_container_width=True
                )

            with col2:

                fig2 = px.scatter(
                    df,
                    x="Amount",
                    y="Probability",
                    color="Prediction",
                    title="Fraud Risk Analysis"
                )

                st.plotly_chart(
                    fig2,
                    use_container_width=True
                )

            st.markdown("---")

            # ---------------------------------------------------
            # SUSPICIOUS PATTERN DETECTION
            # ---------------------------------------------------

            st.subheader("🔍 Suspicious Pattern Detection")

            suspicious = df[
                (df["Probability"] > 0.80)
                &
                (df["Amount"] > 1000)
            ]

            if not suspicious.empty:

                st.dataframe(
                    suspicious,
                    use_container_width=True
                )

            else:

                st.success(
                    "✅ No Major Suspicious Patterns Detected"
                )

        else:

            st.info(
                "No Prediction Data Available"
            )
    # =====================================================
    # NOTIFICATIONS
    # =====================================================

    elif menu == "Notifications":

        st.title("🔔 Notification Center")

        cursor.execute(
            """
            SELECT *
            FROM notifications
            WHERE username=?
            ORDER BY created_at DESC
            """,
            (
                st.session_state.username,
            )
        )

        notifications = cursor.fetchall()

        if notifications:

            notifications_df = pd.DataFrame(
                notifications,
                columns=[
                    "ID",
                    "Username",
                    "Message",
                    "Type",
                    "Read",
                    "Timestamp"
                ]
            )

            st.dataframe(
                notifications_df,
                use_container_width=True
            )

            notification_id = st.number_input(
                "Notification ID",
                min_value=1,
                step=1
            )

            if st.button("Mark As Read"):

                cursor.execute(
                    """
                    UPDATE notifications
                    SET is_read=1
                    WHERE id=?
                    """,
                    (notification_id,)
                )

                conn.commit()

                st.success(
                    "✅ Notification Updated"
                )

                st.rerun()

        else:

            st.info(
                "No Notifications Available"
            )

    # =====================================================
    # SINGLE PREDICTION
    # =====================================================

    elif menu == "Single Prediction":

        st.title("🔍 Real-Time Fraud Prediction")

        amount = st.number_input(
            "Transaction Amount",
            min_value=0.0
        )

        transaction_time = st.number_input(
            "Transaction Time",
            min_value=0.0
        )

        st.markdown("### Transaction Features")

        features = []

        cols = st.columns(4)

        for i in range(28):

            with cols[i % 4]:

                val = st.number_input(
                    f"V{i+1}",
                    value=0.0
                )

                features.append(val)

        if st.button("Analyze Transaction"):

            input_data = np.array(
                [[transaction_time] +
                 features +
                 [amount]]
            )

            scaled_data = scaler.transform(
                input_data
            )

            # =====================================================
            # ENSEMBLE AI ENGINE
            # =====================================================

            # XGBoost
            xgb_prob = xgb_model.predict_proba(
                scaled_data
            )[0][1]

# Random Forest
            rf_prob = rf_model.predict_proba(
                scaled_data
            )[0][1]

# Deep Learning
            dl_prob = dl_model.predict(
                scaled_data,
                verbose=0
            )[0][0]

            # Isolation Forest
            iso_score = iso_model.predict(
                scaled_data
            )[0]

            iso_prob = 1 if iso_score == -1 else 0

            # FINAL ENSEMBLE SCORE
            probability = (
                xgb_prob +
                rf_prob +
                dl_prob +
                iso_prob
            ) / 4
            # =====================================================
            # CONFIDENCE SCORE
            # =====================================================

            prediction = 1 if probability > 0.5 else 0
            
            confidence = abs(
                probability - 0.5
            ) * 200

            st.metric(
                "AI Confidence Score",
                f"{confidence:.2f}%"
            )
                      

            # SAVE PREDICTION
            cursor.execute(
                """
                INSERT INTO predictions
                (username, prediction, probability, amount)
                VALUES (?, ?, ?, ?)
                """,
                (
                    st.session_state.username,
                    str(prediction),
                    float(probability),
                    float(amount)
                )
            )

            conn.commit()

            if prediction == 1:

                st.error(
                    "🚨 Fraudulent Transaction Detected"
                )

            else:

                st.success(
                    "✅ Legitimate Transaction"
                )

            st.metric(
                "Fraud Probability",
                f"{probability:.2%}"
            )

            # GAUGE CHART
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=probability * 100,
                title={'text': "Fraud Risk Score"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "red"},
                }
            ))

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # FRAUD ALERT
            if probability > 0.80:

                cursor.execute(
                    """
                    INSERT INTO fraud_alerts
                    (username, probability, alert_message)
                    VALUES (?, ?, ?)
                    """,
                    (
                        st.session_state.username,
                        float(probability),
                        "High Risk Fraud Detected"
                    )
                )

                conn.commit()

                # CREATE CASE
                cursor.execute(
                    """
                    INSERT INTO fraud_cases
                    (username, probability, amount, priority)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        st.session_state.username,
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

                # ADMIN NOTIFICATION
                cursor.execute(
                    """
                    INSERT INTO notifications
                    (username, message, type)
                    VALUES (?, ?, ?)
                    """,
                    (
                        "admin",
                        f"🚨 Fraud Alert | Probability: {probability:.2%}",
                        "Fraud Alert"
                    )
                )

                conn.commit()

                send_email_alert(
                    probability
                )

                st.warning(
                    "🚨 Fraud Alert Email Sent"
                )

            # PDF REPORT
            report_path = generate_pdf(
                st.session_state.username,
                prediction,
                probability
            )

            with open(report_path, "rb") as file:

                st.download_button(
                    label="📄 Download PDF Report",
                    data=file,
                    file_name="fraud_report.pdf",
                    mime="application/pdf"
                )

    # =====================================================
    # BATCH PREDICTION
    # =====================================================

    elif menu == "Batch Prediction":

        st.title("📁 Batch Fraud Prediction")

        uploaded_file = st.file_uploader(
            "Upload CSV File",
            type=["csv"]
        )

        if uploaded_file is not None:

            data = pd.read_csv(
                uploaded_file
            )

            st.subheader("Uploaded Data")

            st.dataframe(
                data.head(),
                use_container_width=True
            )

            scaled_data = scaler.transform(
                data
            )

            predictions = model.predict(
                scaled_data
            )

            probabilities = model.predict_proba(
                scaled_data
            )[:, 1]

            data["Prediction"] = predictions
            data["Fraud_Probability"] = probabilities

            st.subheader("Prediction Results")

            st.dataframe(
                data.head(),
                use_container_width=True
            )

            csv = data.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download Results CSV",
                data=csv,
                file_name="fraud_predictions.csv",
                mime="text/csv"
            )

    # =====================================================
    # PREDICTION HISTORY
    # =====================================================

    elif menu == "Prediction History":

        st.title("📜 Prediction History")

        cursor.execute(
            """
            SELECT *
            FROM predictions
            WHERE username=?
            ORDER BY transaction_time DESC
            """,
            (st.session_state.username,)
        )

        rows = cursor.fetchall()

        if rows:

            history_df = pd.DataFrame(
                rows,
                columns=[
                    "ID",
                    "Username",
                    "Prediction",
                    "Probability",
                    "Amount",
                    "Timestamp"
                ]
            )

            st.dataframe(
                history_df,
                use_container_width=True
            )

        else:

            st.info(
                "No Prediction History Available"
            )

    # =====================================================
    # ANALYTICS
    # =====================================================

    elif menu == "Analytics":

        st.title("📈 Enterprise Fraud Analytics")

        df = pd.read_csv(
            "data/creditcard.csv"
        )

        total_transactions = len(df)

        fraud_cases = len(
            df[df["Class"] == 1]
        )

        legitimate_cases = len(
            df[df["Class"] == 0]
        )

        fraud_rate = (
            fraud_cases /
            total_transactions
        ) * 100

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Transactions",
                total_transactions
            )

        with col2:
            st.metric(
                "Fraud Cases",
                fraud_cases
            )

        with col3:
            st.metric(
                "Legitimate",
                legitimate_cases
            )

        with col4:
            st.metric(
                "Fraud Rate",
                f"{fraud_rate:.4f}%"
            )

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:

            fig1 = px.pie(
                df,
                names="Class",
                title="Fraud Distribution"
            )

            st.plotly_chart(
                fig1,
                use_container_width=True
            )

        with col2:

            fig2 = px.histogram(
                df,
                x="Amount",
                color="Class",
                title="Transaction Amount Analysis"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    # =====================================================
    # LIVE MONITORING
    # =====================================================

    elif menu == "Live Monitoring":

        if st.session_state.role != "admin":

            st.error("❌ Access Denied")
            st.stop()

        st_autorefresh(
            interval=5000,
            key="monitor_refresh"
        )

        st.title("📡 Real-Time Fraud Monitoring")

        cursor.execute(
            "SELECT COUNT(*) FROM predictions"
        )

        total_transactions = cursor.fetchone()[0]

        cursor.execute(
            """
            SELECT COUNT(*)
            FROM fraud_alerts
            """
        )

        fraud_alerts = cursor.fetchone()[0]

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Transactions",
                total_transactions
            )

        with col2:
            st.metric(
                "Fraud Alerts",
                fraud_alerts
            )

        cursor.execute(
            """
            SELECT *
            FROM predictions
            ORDER BY transaction_time DESC
            LIMIT 20
            """
        )

        tx = cursor.fetchall()

        tx_df = pd.DataFrame(
            tx,
            columns=[
                "ID",
                "Username",
                "Prediction",
                "Probability",
                "Amount",
                "Timestamp"
            ]
        )

        st.dataframe(
            tx_df,
            use_container_width=True
        )

    # =====================================================
    # USER MANAGEMENT
    # =====================================================

    elif menu == "User Management":

        if st.session_state.role != "admin":

            st.error("❌ Access Denied")
            st.stop()

        st.title("👥 User Management System")

        cursor.execute(
            """
            SELECT *
            FROM users
            ORDER BY id DESC
            """
        )

        users = cursor.fetchall()

        users_df = pd.DataFrame(
            users,
            columns=[
                "ID",
                "Username",
                "Password",
                "Role",
                "Status"
            ]
        )

        st.dataframe(
            users_df,
            use_container_width=True
        )

        st.markdown("---")

        # UPDATE USER
        st.subheader("✏️ Update User")

        cursor.execute(
            """
            SELECT id, username
            FROM users
            WHERE username != ?
            """,
            (st.session_state.username,)
        )

        user_list = cursor.fetchall()

        if user_list:

            user_options = {
                f"{u[0]} - {u[1]}": u[0]
                for u in user_list
            }

            selected_user = st.selectbox(
                "Select User",
                list(user_options.keys())
            )

            selected_user_id = user_options[
                selected_user
            ]

            new_role = st.selectbox(
                "Select Role",
                [
                    "user",
                    "analyst",
                    "admin"
                ]
            )

            new_status = st.selectbox(
                "Select Status",
                [
                    "active",
                    "blocked"
                ]
            )

            if st.button("Update User"):

                cursor.execute(
                    """
                    UPDATE users
                    SET role=?, status=?
                    WHERE id=?
                    """,
                    (
                        new_role,
                        new_status,
                        selected_user_id
                    )
                )

                conn.commit()

                st.success(
                    "✅ User Updated"
                )

                st.rerun()

        st.markdown("---")

        # REMOVE USER
        st.subheader("🗑️ Remove User")

        delete_user = st.selectbox(
            "Select User To Remove",
            list(user_options.keys()),
            key="delete_user"
        )

        delete_user_id = user_options[
            delete_user
        ]

        if st.button("Remove User"):

            cursor.execute(
                """
                DELETE FROM users
                WHERE id=?
                """,
                (delete_user_id,)
            )

            conn.commit()

            st.success(
                "✅ User Removed"
            )

            st.rerun()

    # =====================================================
    # FRAUD CASE MANAGEMENT
    # =====================================================

    elif menu == "Fraud Case Management":

        if st.session_state.role != "admin":

            st.error("❌ Access Denied")
            st.stop()

        st.title("🕵️ Fraud Case Management")

        cursor.execute(
            """
            SELECT *
            FROM fraud_cases
            ORDER BY created_at DESC
            """
        )

        cases = cursor.fetchall()

        if cases:

            cases_df = pd.DataFrame(
                cases,
                columns=[
                    "Case ID",
                    "Username",
                    "Probability",
                    "Amount",
                    "Priority",
                    "Status",
                    "Assigned To",
                    "Notes",
                    "Created At"
                ]
            )

            st.dataframe(
                cases_df,
                use_container_width=True
            )

        else:

            st.info(
                "No Fraud Cases Available"
            )

    # =====================================================
    # ADMIN DASHBOARD
    # =====================================================

    elif menu == "Admin Dashboard":

        if st.session_state.role != "admin":

            st.error("❌ Access Denied")
            st.stop()

        st.title("🛠️ Admin Dashboard")

        cursor.execute(
            "SELECT COUNT(*) FROM users"
        )

        total_users = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM predictions"
        )

        total_predictions = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM fraud_cases"
        )

        total_cases = cursor.fetchone()[0]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Users", total_users)

        with col2:
            st.metric("Predictions", total_predictions)

        with col3:
            st.metric("Fraud Cases", total_cases)

    # =====================================================
    # LOGOUT
    # =====================================================

    elif menu == "Logout":

        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.role = ""

        st.rerun()