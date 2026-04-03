# 🚀 Financial News Intelligence & Sentiment Analysis API

A data-driven system that collects financial news, analyzes sentiment using NLP, and exposes insights via a production-ready FastAPI service.

---

## 📌 Overview

This project builds an end-to-end financial intelligence pipeline that:

- Collects real-time financial news headlines for major stocks
- Performs sentiment analysis using Natural Language Processing (NLP)
- Aggregates insights at the stock (ticker) level
- Serves results through a scalable REST API

The system is designed to simulate real-world financial data pipelines used in trading, research, and analytics platforms.

---

## ⚙️ Features

- 📡 Automated financial news collection (web scraping)
- 🧠 NLP-based sentiment analysis (TextBlob)
- 📊 Sentiment aggregation by stock ticker
- 💾 Structured data storage (raw + processed CSV)
- ⚡ FastAPI-powered REST API
- 📖 Interactive API documentation (Swagger UI)
- 🔍 Endpoint-based querying for insights

---

## 🧠 System Architecture

```
Data Source (Finviz)
        ↓
Web Scraping (BeautifulSoup)
        ↓
Data Cleaning (Pandas)
        ↓
Sentiment Analysis (TextBlob NLP)
        ↓
Storage (CSV Files)
        ↓
FastAPI (API Layer)
        ↓
Client (User / Application)
```

---

## 🛠️ Tech Stack

- Python
- Pandas
- BeautifulSoup (Web Scraping)
- TextBlob (NLP Sentiment Analysis)
- FastAPI (API Framework)
- Uvicorn (ASGI Server)

---

## 🔄 Data Pipeline

1. Scrape financial headlines from Finviz  
2. Extract:
   - Ticker  
   - Timestamp  
   - Headline  
3. Apply sentiment scoring using NLP  
4. Aggregate sentiment per ticker  
5. Save:
   - Raw data → `data/raw/finance_headlines.csv`  
   - Processed data → `data/processed/sentiment_summary.csv`  

---

## 🌐 API Endpoints

### 🔹 Home
```
GET /
```

Returns API status.

---

### 🔹 Sentiment Summary
```
GET /sentiment-summary
```

Returns aggregated sentiment scores for all tracked stocks.

---

### 🔹 Headlines by Ticker
```
GET /headlines/{ticker}
```

Example:
```
/headlines/NVDA
```

Returns:
- Headlines  
- Timestamp  
- Sentiment score  

---

## 📸 Demo

### 🔹 API Overview
![API Overview](reports/api_1_overview.png)

---

### 🔹 API Demo (Live Request)
![API Demo](reports/api_2_demo.png)

---

## ▶️ How to Run

### 1. Clone the repository
```
git clone https://github.com/yourusername/financial-research-tracker.git
cd financial-research-tracker
```

---

### 2. Install dependencies
```
pip install -r requirements.txt
```

---

### 3. Run the API
```
uvicorn app.main:app --reload
```

---

### 4. Open Swagger UI
```
http://127.0.0.1:8000/docs
```

---

## 🚀 Future Improvements

- Real-time data streaming  
- Advanced NLP models (Transformers / FinBERT)  
- Database integration (PostgreSQL / MongoDB)  
- Dashboard visualization (Streamlit)  
- Historical trend analysis  
- Alert system for sentiment spikes  

---

## 💡 Use Cases

- Algorithmic trading research  
- Market sentiment tracking  
- Financial analytics platforms  
- Investment decision support tools  

---

## 👨‍💻 Author

Moses Gershom Tizhe  
Medical Student | Data Scientist | Machine Learning Engineer  

---

## ⭐️ Final Note

This project demonstrates the ability to build end-to-end data systems combining:

- Data Engineering  
- NLP  
- API Development  

Designed with real-world financial applications in mind.