from fastapi import FastAPI
import requests
from performance_summary import generate_performance_summary

app = FastAPI()

# 🔹 Fetch from "database service" (test.py)
def fetch_candidate():
    response = requests.get("http://127.0.0.1:9000/candidate")
    return response.json()

@app.post("/generate-summary")
def get_summary():

    # ✅ Data comes from external service (test.py)
    data = fetch_candidate()

    result = generate_performance_summary(data)
    return result