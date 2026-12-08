from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

OUTPUT = r"c:\Users\ezhil\OneDrive\Desktop\AIML\MediCare_AI_Simple_Project_Report.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Title2", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=26, leading=32, alignment=TA_CENTER, textColor=colors.HexColor("#17365D"), spaceAfter=14))
styles.add(ParagraphStyle(name="Subtitle2", parent=styles["Normal"], fontSize=13, leading=18, alignment=TA_CENTER, textColor=colors.HexColor("#376A9B"), spaceAfter=8))
styles.add(ParagraphStyle(name="Heading2A", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=colors.HexColor("#17365D"), spaceBefore=8, spaceAfter=7))
styles.add(ParagraphStyle(name="Heading3A", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=colors.HexColor("#376A9B"), spaceBefore=7, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyA", parent=styles["BodyText"], fontSize=10, leading=15, textColor=colors.HexColor("#333333"), spaceAfter=7))
styles.add(ParagraphStyle(name="BulletA", parent=styles["BodyText"], fontSize=10, leading=15, leftIndent=18, firstLineIndent=-10, bulletIndent=8, spaceAfter=5))
styles.add(ParagraphStyle(name="TableHeadA", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.white))
styles.add(ParagraphStyle(name="TableCellA", parent=styles["Normal"], fontSize=8.5, leading=12))

story = []
story.extend([
    Spacer(1, 1.25*inch),
    Paragraph("MediCare AI", styles["Title2"]),
    Paragraph("A Simple Guide to the Disease Prediction Project", styles["Subtitle2"]),
    Spacer(1, 0.35*inch),
])

summary = Table([
    ["Project name", "MediCare AI - Disease Prediction System"],
    ["Main purpose", "Estimate heart-disease risk from health information"],
    ["Main technology", "Python, Flask and machine learning"],
    ["Best used for", "Learning, demonstration and project presentation"],
], colWidths=[1.45*inch, 4.55*inch])
summary.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#376A9B")),
    ("TEXTCOLOR", (0,0), (0,-1), colors.white),
    ("BACKGROUND", (1,0), (1,-1), colors.HexColor("#F3F6FA")),
    ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),
    ("FONTNAME", (1,0), (1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#BCC8D5")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING", (0,0), (-1,-1), 9),
    ("BOTTOMPADDING", (0,0), (-1,-1), 9),
]))
story.extend([summary, Spacer(1, 0.7*inch),
    Paragraph("<b>Important note:</b> This application is a study and demonstration project. It does not replace a doctor, a hospital test or professional medical advice.", styles["BodyA"]),
    PageBreak()
])

def heading(text):
    story.append(Paragraph(text, styles["Heading2A"]))

def subheading(text):
    story.append(Paragraph(text, styles["Heading3A"]))

def para(text):
    story.append(Paragraph(text, styles["BodyA"]))

def bullets(items):
    for item in items:
        story.append(Paragraph("• " + item, styles["BulletA"]))

def simple_table(headers, rows, widths):
    data = [[Paragraph(h, styles["TableHeadA"]) for h in headers]]
    data += [[Paragraph(str(v), styles["TableCellA"]) for v in row] for row in rows]
    table = Table(data, colWidths=widths, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17365D")),
        ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#CAD4DF")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#F5F7FA")]),
        ("TOPPADDING", (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ]))
    story.extend([table, Spacer(1, 7)])

heading("1. What This Project Does")
para("MediCare AI is a website that asks a user to enter basic heart-health information. The system uses a trained machine-learning model to place the result into one of two groups: Low Risk or High Risk. It also gives general health suggestions and keeps the result in the user's account history.")
subheading("In everyday words")
bullets([
    "A person registers and logs in.",
    "The person enters details such as age, blood pressure, cholesterol and heart rate.",
    "The system calculates a result in a few seconds.",
    "The result shows whether the model considers the case low or high risk.",
    "Simple suggestions are displayed for follow-up and healthy habits.",
    "The person can review, download or clear the saved results.",
])

heading("2. Why This Project Is Useful")
para("Many health risks depend on several measurements together. It can be difficult for a person to understand how age, blood pressure, cholesterol and exercise symptoms affect the overall result. This project organizes those details and makes the process easy to demonstrate through a website.")
bullets([
    "It helps people understand important heart-health factors.",
    "It demonstrates how artificial intelligence can work inside a web application.",
    "It provides an accessible learning example for students.",
    "It saves prediction history for later viewing.",
    "It encourages users to discuss concerns with a qualified medical professional.",
])

heading("3. What the User Needs to Enter")
para("The system currently uses thirteen health inputs. These inputs are all required for a cardiovascular prediction.")
feature_rows = [
    ["Age", "How old the person is"],
    ["Sex", "Recorded as 0 or 1 in the model"],
    ["Chest pain type", "A numerical code from 0 to 3"],
    ["Resting blood pressure", "Blood pressure at rest"],
    ["Cholesterol", "Blood cholesterol level"],
    ["Fasting blood sugar", "Whether sugar is above 120 mg/dl"],
    ["Resting ECG", "A numerical code describing ECG result"],
    ["Maximum heart rate", "Highest heart rate reached"],
    ["Exercise angina", "Chest pain during exercise"],
    ["Oldpeak", "ST depression measurement"],
    ["Slope", "Numerical ECG slope category"],
    ["Major vessels", "Number of major blood vessels, 0 to 4"],
    ["Thalassemia", "Numerical category from 0 to 3"],
]
simple_table(["Input", "Simple meaning"], feature_rows, [1.55*inch, 4.45*inch])

heading("4. How the Prediction Works")
subheading("Step 1: Collect information")
para("The user enters the thirteen values in a form. The website checks for missing values, invalid numbers and values outside the allowed range.")
subheading("Step 2: Prepare the information")
para("A StandardScaler changes the values into a form the machine-learning model can understand. This step keeps larger numbers, such as cholesterol, from being treated unfairly when compared with smaller values.")
subheading("Step 3: Use the machine-learning model")
para("The application uses a Random Forest model. It combines the results of many decision trees and chooses a prediction. The model is stored in a file named disease_model.pkl.")
subheading("Step 4: Return a result")
para("The system shows Low Risk or High Risk and a confidence percentage. The confidence is a value produced by the model for the selected result. It is not a definite medical diagnosis.")
subheading("Step 5: Save the result")
para("The result, entered values and health suggestions are saved in a local SQLite database. Only the logged-in account can view and download its own prediction history.")

heading("5. Main Parts of the Website")
main_parts = [
    ["Home page", "Introduces the application and provides navigation."],
    ["Register and login", "Creates accounts and protects private information."],
    ["Dashboard", "Shows recent prediction records."],
    ["Prediction page", "Collects health information and submits it for prediction."],
    ["Result page", "Displays the predicted risk, confidence and suggestions."],
    ["History page", "Shows previous records and offers PDF download or clearing."],
    ["Image check", "Allows an image upload for a basic injury-guidance demonstration."],
    ["About and contact", "Explains the project and project contact information."],
]
simple_table(["Page", "What it does"], main_parts, [1.55*inch, 4.45*inch])

heading("6. How the System Is Organized")
architecture = [
    ["Presentation", "HTML, CSS and JavaScript show pages and collect user input."],
    ["Application", "Flask receives requests, validates information and controls the pages."],
    ["Machine-learning layer", "The scaler prepares values and the Random Forest makes predictions."],
    ["Database", "SQLite stores accounts and prediction history."],
    ["Image feature", "An optional Hugging Face service may describe uploaded images."],
    ["Deployment", "Docker and Gunicorn allow the application to run on a server."],
]
simple_table(["Part", "Role"], architecture, [1.55*inch, 4.45*inch])

heading("7. Health Suggestions")
para("The suggestions are written from a combination of the predicted risk and specific entered values. For example:")
bullets([
    "High cholesterol may lead to a suggestion to review cholesterol with a doctor.",
    "High resting blood pressure may lead to a sodium-reduction suggestion.",
    "A fasting blood-sugar concern may lead to diabetes-screening guidance.",
    "Exercise chest pain may lead to avoiding strenuous activity until reviewed.",
    "Every result includes a reminder that the software is not a medical diagnosis.",
])

heading("8. Account and Data Safety")
subheading("What the application does")
bullets([
    "Passwords are converted to secure password hashes before storage.",
    "Private pages and prediction APIs require a user to be logged in.",
    "A prediction is linked to the account that created it.",
    "The application does not display records from another account.",
    "The secret key and Hugging Face token can be supplied through environment settings.",
])
subheading("What should be improved for real use")
para("A local project account system is not enough for clinical or public use. A real version needs HTTPS, stronger session controls, CSRF protection, regular security testing, password reset procedures, secure file storage, privacy policies and a production database.")

heading("9. How to Run the Project")
subheading("Main steps")
bullets([
    "Install Python and the packages listed in requirements.txt.",
    "Open the single-file application folder.",
    "Run python train_model.py if you want to create the model again.",
    "Start the website with python app.py.",
    "Open http://127.0.0.1:5000 in a browser.",
    "Alternatively, run docker compose up --build to start it with Docker.",
])
subheading("Useful files")
simple_table(["File", "Purpose"], [
    ["app.py", "Contains routes, validation, database and prediction logic."],
    ["train_model.py", "Creates the dataset and trains the model."],
    ["disease_model.pkl", "Stores the trained Random Forest model."],
    ["scaler.pkl", "Stores the fitted data-scaling settings."],
    ["app.db", "Stores registered users and prediction history."],
    ["templates/", "Contains the website HTML pages."],
    ["static/", "Contains stylesheets and browser JavaScript."],
], [1.65*inch, 4.35*inch])

heading("10. Testing and Current Limitations")
subheading("Testing included")
bullets([
    "A basic pytest test checks whether the home page loads successfully.",
    "test_api.py demonstrates registration, login, prediction and history operations.",
    "The project should receive more automated tests for edge cases and security.",
])
subheading("Important limitations")
bullets([
    "The model is trained on generated data, not a validated real patient database.",
    "The result cannot prove that a person has or does not have heart disease.",
    "The image-analysis feature is not a medical image diagnosis.",
    "SQLite is suitable for a local demonstration but may not handle heavy traffic.",
    "The project needs better explanation, validation and medical expert review before clinical use.",
])

heading("11. Advantages")
bullets([
    "Easy to understand and demonstrate.",
    "Uses one main Python web framework.",
    "Includes real account login and saved history.",
    "Combines machine learning with a user-friendly interface.",
    "Can be run locally or with Docker.",
    "Provides a strong base for future project development.",
])

heading("12. Possible Improvements")
bullets([
    "Use a trusted and validated heart-disease dataset.",
    "Test the model using more reliable medical evaluation methods.",
    "Add charts showing how health factors contribute to the result.",
    "Add doctor and administrator accounts.",
    "Improve mobile design and accessibility.",
    "Use PostgreSQL for a larger production database.",
    "Use secure cloud storage for uploaded images.",
    "Add stronger security, logging and automatic backup systems.",
    "Support multiple languages.",
    "Work with medical experts before using the system for patient care.",
])

heading("13. Final Summary")
para("MediCare AI is a complete academic demonstration of an intelligent web application. It shows how a user interface, login system, database, machine-learning model and downloadable history can be combined in one project.")
para("The project is valuable for learning and presentation because it covers Python development, Flask routing, machine learning, data validation, database storage and deployment. It is not a final medical product. It should only be used to learn, demonstrate and encourage preventive discussion with a healthcare professional.")

story.append(Spacer(1, 12))
final_box = Table([[Paragraph("Thank you for reviewing the MediCare AI project", styles["Subtitle2"])]], colWidths=[6*inch])
final_box.setStyle(TableStyle([
    ("BOX", (0,0), (-1,-1), 0.8, colors.HexColor("#376A9B")),
    ("TOPPADDING", (0,0), (-1,-1), 12),
    ("BOTTOMPADDING", (0,0), (-1,-1), 12),
]))
story.append(final_box)

def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#17365D"))
    canvas.rect(0, A4[1]-0.28*inch, A4[0], 0.28*inch, 0, 1)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.drawString(0.65*inch, 0.38*inch, "MediCare AI - Easy-to-Understand Project Report")
    canvas.drawRightString(A4[0]-0.65*inch, 0.38*inch, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(OUTPUT, pagesize=A4, rightMargin=0.65*inch, leftMargin=0.65*inch, topMargin=0.55*inch, bottomMargin=0.55*inch, title="MediCare AI - Easy-to-Understand Project Report", author="Project Documentation")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(OUTPUT)
