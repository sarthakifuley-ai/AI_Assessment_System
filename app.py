import requests
from dash import Dash, html, dcc, Input, Output
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

# Create Dash app
app = Dash(__name__)

# UI
app.layout = html.Div([
    html.H1("Performance Summary Generator"),

    html.Button("Generate PDF Report", id="btn"),

    dcc.Download(id="download")
])

# 🔹 Call FastAPI (NO DATA SENT — backend handles it)
def fetch_summary():
    response = requests.post(
        "http://127.0.0.1:8000/generate-summary"
    )
    return response.json()


# 🔹 FORMAT AI SUMMARY
def format_summary(text):
    text = text.replace("**", "")

    lines = text.split("\n")
    formatted = [line.strip() for line in lines if line.strip()]

    return "<br/><br/>".join(formatted)


# 🔹 CREATE PDF
def create_pdf(data):
    file_path = "report.pdf"

    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Candidate Report", styles['Title']))
    content.append(Spacer(1, 20))

    content.append(Paragraph(f"Name: {data['candidate_name']}", styles['Normal']))
    content.append(Paragraph(f"Domain: {data['domain']}", styles['Normal']))
    content.append(Paragraph(f"Percentage: {data['percentage']}%", styles['Normal']))

    content.append(Spacer(1, 10))

    content.append(Paragraph("Strong Areas:", styles['Heading2']))
    content.append(Paragraph(", ".join(data['strong_areas']), styles['Normal']))

    content.append(Paragraph("Weak Areas:", styles['Heading2']))
    content.append(Paragraph(", ".join(data['weak_areas']), styles['Normal']))

    content.append(Spacer(1, 10))

    content.append(Paragraph("AI Summary:", styles['Heading2']))

    formatted_summary = format_summary(data['ai_summary'])
    content.append(Paragraph(formatted_summary, styles['BodyText']))

    doc.build(content)

    return file_path


# 🔹 BUTTON LOGIC
@app.callback(
    Output("download", "data"),
    Input("btn", "n_clicks"),
    prevent_initial_call=True
)
def generate(n):

    # ✅ NO dummy here — everything comes from backend
    result = fetch_summary()

    pdf = create_pdf(result)

    return dcc.send_file(pdf)


# RUN
if __name__ == "__main__":
    app.run(debug=True)