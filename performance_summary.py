import requests

def analyze_performance(data):
    results = data["question_results"]

    strong = []
    weak = []
    total = 0

    for q in results:
        total += q["score"]
        if q["score"] >= 1:
            strong.append(q["topic"])
        else:
            weak.append(q["topic"])

    avg_score = total / len(results) if results else 0

    return strong, weak, avg_score


def generate_performance_summary(data):

    percentage = (data["final_score"] / data["max_score"]) * 100

    strong, weak, avg_score = analyze_performance(data)

    prompt = f"""
    Candidate Name: {data['candidate_name']}
    Domain: {data['domain']}
    Percentage: {percentage:.2f}%

    Strong Areas: {', '.join(strong)}
    Weak Areas: {', '.join(weak)}

    Generate a professional performance summary with:
    - Performance level
    - Strengths
    - Weaknesses
    - Recommendations
    """

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        ai_text = response.json().get("response", "")

    except Exception as e:
        ai_text = f"Error generating summary: {str(e)}"

    return {
        "candidate_name": data["candidate_name"],
        "domain": data["domain"],
        "percentage": round(percentage, 2),
        "average_score": round(avg_score, 2),
        "strong_areas": strong,
        "weak_areas": weak,
        "ai_summary": ai_text
    }