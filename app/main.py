from fastapi import FastAPI
import pandas as pd

app = FastAPI(
    title="Financial Research Tracker API",
    description="API for stock news sentiment tracking and headline retrieval",
    version="1.0.0"
)

# Load saved CSV files
sentiment_summary = pd.read_csv("data/processed/sentiment_summary.csv")
finance_headlines = pd.read_csv("data/raw/finance_headlines.csv")


@app.get("/")
def home():
    return {
        "message": "Financial Research Tracker API is running"
    }


@app.get("/sentiment-summary")
def get_sentiment_summary():
    return sentiment_summary.to_dict(orient="records")


@app.get("/headlines/{ticker}")
def get_headlines(ticker: str):
    ticker = ticker.upper()
    filtered = finance_headlines[finance_headlines["ticker"] == ticker]

    if filtered.empty:
        return {"error": f"No headlines found for ticker '{ticker}'"}

    return filtered.to_dict(orient="records")