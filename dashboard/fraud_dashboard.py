import streamlit as st
import pandas as pd
from pymongo import MongoClient
import time

# Page settings
st.set_page_config(page_title="Fraud Detection Dashboard", layout="wide")

st.title("🚨 Real-Time Fraud Detection Monitoring")

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["fraud_detection"]
collection = db["transactions"]

placeholder = st.empty()

while True:

    data = list(collection.find())

    if len(data) > 0:

        df = pd.DataFrame(data)

        # remove MongoDB ObjectId column
        df = df.drop(columns=["_id"], errors="ignore")

        with placeholder.container():

            st.subheader("System Metrics")

            col1, col2, col3, col4 = st.columns(4)

            total_transactions = len(df)
            high_risk = len(df[df["risk"] == "HIGH"])
            medium_risk = len(df[df["risk"] == "MEDIUM"])
            low_risk = len(df[df["risk"] == "LOW"])

            col1.metric("Total Transactions", total_transactions)
            col2.metric("High Risk Alerts", high_risk)
            col3.metric("Medium Risk", medium_risk)
            col4.metric("Low Risk", low_risk)

            st.divider()

            col5, col6 = st.columns(2)

            # Risk distribution chart
            with col5:

                st.subheader("Risk Distribution")

                if "risk" in df.columns:
                    risk_counts = df["risk"].value_counts()
                    st.bar_chart(risk_counts)

            # Transaction amount chart
            with col6:

                st.subheader("Transaction Amount Distribution")

                if "amount" in df.columns:
                    st.bar_chart(df["amount"])

            st.divider()

            col7, col8 = st.columns(2)

            # Fraud by location
            with col7:

                st.subheader("Fraud by Location")

                if "location" in df.columns:
                    location_counts = (
                        df[df["risk"] == "HIGH"]["location"]
                        .value_counts()
                    )

                    if not location_counts.empty:
                        st.bar_chart(location_counts)

            # Risk score distribution
            with col8:

                st.subheader("Fraud Score Distribution")

                if "final_score" in df.columns:
                    st.bar_chart(df["final_score"])

            st.divider()

            st.subheader("🚨 High Risk Fraud Alerts")

            if "risk" in df.columns:

                high_risk_df = df[df["risk"] == "HIGH"]

                if len(high_risk_df) > 0:

                    st.dataframe(
                        high_risk_df.sort_values(
                            by="final_score",
                            ascending=False
                        ).head(10),
                        width="stretch"
                    )

                else:

                    st.success("No high risk transactions detected.")

            st.divider()

            st.subheader("Recent Transactions")

            columns_to_show = [
                "transaction_id",
                "amount",
                "location",
                "device",
                "ml_probability",
                "behavior_score",
                "final_score",
                "risk"
            ]

            existing_columns = [c for c in columns_to_show if c in df.columns]

            st.dataframe(
                df[existing_columns].tail(20),
                width="stretch"
            )

    else:

        st.warning("Waiting for transaction data...")

    time.sleep(2)