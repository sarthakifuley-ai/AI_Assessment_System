from fastapi import FastAPI

app = FastAPI()

@app.get("/candidate")
def get_candidate():
    return {
        "candidate_name": "Sarthaki",
        "domain": "DSA",
        "final_score": 8,
        "max_score": 10,
        "question_results": [
            {"topic": "Arrays", "score": 1},
            {"topic": "Linked List", "score": 0},
            {"topic": "Trees", "score": 1},
            {"topic": "Graphs", "score": 0},
            {"topic": "DP", "score": 1}
        ]
    }