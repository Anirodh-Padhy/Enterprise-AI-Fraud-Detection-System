from fpdf import FPDF

# ---------------------------------------------------
# GENERATE PDF REPORT
# ---------------------------------------------------

def generate_pdf(
    username,
    prediction,
    probability
):

    pdf = FPDF()

    pdf.add_page()

    # Title
    pdf.set_font(
        "Arial",
        "B",
        18
    )

    pdf.cell(
        200,
        10,
        txt="Fraud Detection Report",
        ln=True,
        align='C'
    )

    pdf.ln(20)

    # Content
    pdf.set_font(
        "Arial",
        size=12
    )

    pdf.cell(
        200,
        10,
        txt=f"User: {username}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Prediction: {prediction}",
        ln=True
    )

    pdf.cell(
        200,
        10,
        txt=f"Fraud Probability: {probability:.2%}",
        ln=True
    )

    path = f"reports/{username}_fraud_report.pdf"

    pdf.output(path)

    return path