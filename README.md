# Real-Time Fraud Detection System with Streaming Data

## Overview

This project implements a **Real-Time Fraud Detection System** that processes financial transactions as they arrive and detects potentially fraudulent activity using **machine learning and behavioral analysis**.

The system uses **Apache Kafka for streaming**, **Python-based ML models for fraud detection**, **MongoDB for storing results**, and a **Streamlit dashboard for real-time monitoring**.

This architecture demonstrates how modern fintech systems process high-volume transaction streams and identify suspicious patterns in real time.

---

## System Architecture

Transaction Generator
→ Kafka Producer
→ Kafka Topic
→ Consumer Service
→ ML Fraud Detection Model
→ Behavioral Fraud Analysis
→ Risk Scoring Engine
→ MongoDB Storage
→ Streamlit Real-Time Dashboard

---
## System Architecture Diagram

```
                   ┌─────────────────────────┐
                   │ Transaction Generator   │
                   │ (Producer Service)      │
                   └─────────────┬───────────┘
                                 │
                                 ▼
                      ┌───────────────────┐
                      │ Apache Kafka      │
                      │ Streaming Topic   │
                      └─────────┬─────────┘
                                │
                                ▼
                    ┌─────────────────────────┐
                    │ Fraud Detection Consumer│
                    │ (Python Service)        │
                    └──────────┬──────────────┘
                               │
               ┌───────────────┼────────────────┐
               │                               │
               ▼                               ▼
   ┌────────────────────┐         ┌────────────────────────┐
   │ ML Fraud Model     │         │ Behavior Analysis      │
   │ Random Forest      │         │ Location / Device /    │
   │ Probability Score  │         │ Velocity Detection     │
   └─────────────┬──────┘         └──────────────┬─────────┘
                 │                               │
                 └───────────────┬───────────────┘
                                 ▼
                       ┌─────────────────────┐
                       │ Risk Scoring Engine │
                       │ LOW / MEDIUM / HIGH │
                       └───────────┬─────────┘
                                   │
                                   ▼
                       ┌─────────────────────┐
                       │ MongoDB Database    │
                       │ Transaction Storage │
                       └───────────┬─────────┘
                                   │
                                   ▼
                       ┌─────────────────────┐
                       │ Streamlit Dashboard │
                       │ Real-Time Monitoring│
                       └─────────────────────┘
```

### Data Flow

1. A **transaction generator** simulates financial transactions.
2. The transactions are streamed through **Apache Kafka**.
3. A **consumer service** reads transactions in real time.
4. The system evaluates fraud using:

   * a **machine learning model**
   * **behavioral anomaly detection**
5. A **risk score** is calculated.
6. Results are stored in **MongoDB**.
7. A **Streamlit dashboard** visualizes fraud alerts and system metrics.


## Features

### Real-Time Streaming

Transactions are continuously generated and sent to **Kafka topics** where they are processed in real time.

### Machine Learning Fraud Detection

A **Random Forest classifier** predicts fraud probability using transaction features.

### Behavioral Fraud Detection

Behavioral rules detect anomalies such as:

* Sudden location changes
* Device changes
* Rapid consecutive transactions
* Spending spikes

### Risk Scoring Engine

Fraud risk is calculated using:

Final Score = (ML Probability × 0.6) + (Behavior Score × 0.4)

Risk Levels:

| Score     | Risk   |
| --------- | ------ |
| 0 – 0.3   | Low    |
| 0.3 – 0.6 | Medium |
| > 0.6     | High   |

### MongoDB Data Storage

All processed transactions are stored in MongoDB for:

* historical analysis
* monitoring
* dashboard visualization

### Real-Time Monitoring Dashboard

The Streamlit dashboard displays:

* Total transactions
* High risk fraud alerts
* Risk distribution
* Transaction trends
* Fraud alerts table
* Location-based fraud analysis

---

## Project Structure

```
Real-Time-Fraud-Detection
│
├── data
│   └── creditcard.csv
│
├── producer
│   └── transaction_producer.py
│
├── consumer
│   └── transaction_consumer.py
│
├── model
│   ├── train_model.py
│   ├── fraud_predictor.py
│   └── behavior_model.py
│
├── database
│   └── mongo_db.py
│
├── dashboard
│   └── fraud_dashboard.py
│
├── docker
│   └── docker-compose.yml
│
├── requirements.txt
│
└── README.md
```

---

## Technology Stack

| Component            | Technology   |
| -------------------- | ------------ |
| Streaming            | Apache Kafka |
| Machine Learning     | Scikit-learn |
| Behavioral Analysis  | Python       |
| Database             | MongoDB      |
| Dashboard            | Streamlit    |
| Containerization     | Docker       |
| Programming Language | Python       |

---

## Dataset

The ML model is trained using the **Credit Card Fraud Detection Dataset**.

Dataset Source:
Kaggle – Credit Card Fraud Detection Dataset

Features include:

* Transaction time
* Transaction amount
* 28 anonymized features
* Fraud label

---

## Installation

### 1. Clone Repository

```
git clone https://github.com/yourusername/real-time-fraud-detection.git
cd real-time-fraud-detection
```

### 2. Create Virtual Environment

```
python -m venv venv
```

Activate environment:

Windows

```
venv\Scripts\activate
```

Linux / Mac

```
source venv/bin/activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

### 4. Start Kafka with Docker

```
docker-compose up
```

---

### 5. Start Transaction Producer

```
python producer/transaction_producer.py
```

---

### 6. Start Fraud Detection Consumer

```
python -m consumer.transaction_consumer
```

---

### 7. Run Dashboard

```
streamlit run dashboard/fraud_dashboard.py
```

Open in browser:

```
http://localhost:8501
```

---

## Example Fraud Detection Flow

Incoming Transaction

```
{
 "transaction_id": 5211,
 "amount": 18000,
 "location": "Chennai",
 "device": "mobile"
}
```

ML Model Prediction

```
ml_probability = 0.42
```

Behavior Analysis

```
behavior_score = 0.50
```

Final Risk Score

```
final_score = 0.46
risk = MEDIUM
```

Stored MongoDB Document

```
{
 "transaction_id": 5211,
 "amount": 18000,
 "location": "Chennai",
 "device": "mobile",
 "ml_probability": 0.42,
 "behavior_score": 0.50,
 "final_score": 0.46,
 "risk": "MEDIUM"
}
```

---

## Dashboard Features

The dashboard visualizes live data including:

* Total transactions
* High risk fraud alerts
* Medium risk alerts
* Risk distribution charts
* Transaction amount distribution
* Fraud by location
* Real-time transaction table

---

## Future Improvements

Potential upgrades for a production-scale system:

* Graph-based fraud detection
* Spark Streaming for high-volume processing
* Online learning models
* Feature store integration
* Alerting system (email/SMS)
* Geo-based fraud heatmaps
* Kubernetes deployment

---

## Skills Demonstrated

This project demonstrates several industry-relevant skills:

Machine Learning

* classification models
* fraud detection algorithms

Data Engineering

* real-time streaming pipelines
* Kafka event processing

Backend Systems

* microservices architecture
* database integration

Data Visualization

* real-time monitoring dashboards

---

## Use Cases

* Banking fraud detection
* Payment gateway monitoring
* Financial transaction security
* Fintech risk analysis
* Cybersecurity anomaly detection

---

## Author

Dharma Reddy

Computer Science Student
Interested in Data Science, Machine Learning, and AI Systems

---

## License

This project is for educational and research purposes.
