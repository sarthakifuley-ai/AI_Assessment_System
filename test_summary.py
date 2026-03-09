from performance_summary import generate_performance_summary

sample_data = {
    "candidate_name": "Sarthaki",
    "domain": "AI/ML",
    "final_score": 7.5,
    "max_score": 10,
    "question_results": [
        {"topic": "Machine Learning", "score": 1},
        {"topic": "Deep Learning", "score": 0},
        {"topic": "Python", "score": 1}
    ]
}

print(generate_performance_summary(sample_data))