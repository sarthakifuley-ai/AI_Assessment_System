import requests

def generate_performance_summary(data):

    percentage = (data["final_score"] / data["max_score"]) * 100

    prompt = f"""
    Candidate Name: {data['candidate_name']}
    Domain: {data['domain']}
    Percentage: {percentage}%

    Question Results:
    {data['question_results']}

    Generate a professional AI-based performance summary including:
    - Performance level
    - Strength areas
    - Weak areas
    - Recommendation
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]