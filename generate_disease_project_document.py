from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
from reportlab.pdfbase.pdfmetrics import stringWidth
from datetime import date

OUTPUT = r"c:\Users\ezhil\OneDrive\Desktop\AIML\MediCare_AI_Project_Detailed_Report.pdf"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=28, leading=34, alignment=TA_CENTER, textColor=colors.HexColor("#122647"), spaceAfter=18))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontSize=14, leading=20, alignment=TA_CENTER, textColor=colors.HexColor("#1b7ac5")))
styles.add(ParagraphStyle(name="Section", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=17, leading=21, textColor=colors.HexColor("#122647"), spaceBefore=10, spaceAfter=8))
styles.add(ParagraphStyle(name="Subsection", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=colors.HexColor("#1b7ac5"), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontSize=9.5, leading=14, textColor=colors.HexColor("#30343b"), spaceAfter=5))
styles.add(ParagraphStyle(name="Small", parent=styles["BodyText"], fontSize=8, leading=11, textColor=colors.HexColor("#555555")))
styles.add(ParagraphStyle(name="BulletCustom", parent=styles["BodyText"], fontSize=9.3, leading=13.5, leftIndent=16, firstLineIndent=-8, bulletIndent=8, spaceAfter=3))
styles.add(ParagraphStyle(name="TableHead", parent=styles["Small"], fontName="Helvetica-Bold", alignment=TA_LEFT, textColor=colors.white))
styles.add(ParagraphStyle(name="TableCell", parent=styles["Small"], fontSize=7.5, leading=10))

story = []

story += [Spacer(1, 1.2*inch), Paragraph("MEDICARE AI", styles["CoverTitle"]),
          Paragraph("Disease Prediction System", styles["CoverSub"]), Spacer(1, 0.35*inch),
          Paragraph("Detailed Project Report", styles["CoverSub"]), Spacer(1, 0.7*inch)]

cover_data = [
    ["Project Type", "AI-assisted healthcare web application"],
    ["Primary Domain", "Cardiovascular disease risk prediction"],
    ["Technology", "Python, Flask, Machine Learning, SQLite"],
    ["Prepared On", date(2026, 12, 8).isoformat()],
]
cover_table = Table(cover_data, colWidths=[1.55*inch, 4.45*inch], hAlign="CENTER")
cover_table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (0,-1), colors.HexColor("#1b7ac5")),
    ("TEXTCOLOR", (0,0), (0,-1), colors.white),
    ("BACKGROUND", (1,0), (1,-1), colors.HexColor("#f1f5f9")),
    ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),
    ("FONTNAME", (1,0), (1,-1), "Helvetica"),
    ("FONTSIZE", (0,0), (-1,-1), 9),
    ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#b8c7d9")),
    ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ("TOPPADDING", (0,0), (-1,-1), 9),
    ("BOTTOMPADDING", (0,0), (-1,-1), 9),
]))
story += [cover_table, Spacer(1, 1.15*inch),
          Paragraph("<b>Important:</b> This application is an academic and decision-support demonstration. It must not be used as a substitute for professional diagnosis or emergency medical care.", styles["Small"]), PageBreak()]

# Table of contents
story += [Paragraph("Table of Contents", styles["Section"])]
toc = [
    ("1", "Project Summary"), ("2", "Problem Statement and Objectives"),
    ("3", "Functional Scope"), ("4", "System Architecture"),
    ("5", "Dataset and Machine Learning Model"), ("6", "Feature Specification"),
    ("7", "Application Modules"), ("8", "Database Design"),
    ("9", "API and Route Reference"), ("10", "User Interface and Workflow"),
    ("11", "Security and Validation"), ("12", "Deployment and Configuration"),
    ("13", "Testing and Known Constraints"), ("14", "Advantages, Limitations and Future Enhancements"),
    ("15", "Conclusion")
]
toc_rows = [[f"{n}", title] for n, title in toc]
toc_table = Table(toc_rows, colWidths=[0.45*inch, 5.8*inch])
toc_table.setStyle(TableStyle([
    ("FONTNAME", (0,0), (0,-1), "Helvetica-Bold"), ("TEXTCOLOR", (0,0), (0,-1), colors.HexColor("#1b7ac5")),
    ("FONTSIZE", (0,0), (-1,-1), 10), ("BOTTOMPADDING", (0,0), (-1,-1), 7),
    ("LINEBELOW", (0,0), (-1,-1), 0.25, colors.HexColor("#d9e2ec")),
]))
story += [toc_table, PageBreak()]

def heading(text): story.append(Paragraph(text, styles["Section"]))
def subheading(text): story.append(Paragraph(text, styles["Subsection"]))
def para(text): story.append(Paragraph(text, styles["BodyCustom"]))
def bullets(items):
    for item in items:
        story.append(Paragraph("• " + item, styles["BulletCustom"]))

def two_col_table(headers, rows, widths=(2.2*inch, 3.8*inch)):
    data = [[Paragraph(headers[0], styles["TableHead"]), Paragraph(headers[1] if len(headers)>1 else "", styles["TableHead"])]]
    for row in rows:
        data.append([Paragraph(str(row[0]), styles["TableCell"]), Paragraph(str(row[1]), styles["TableCell"])])
    t = Table(data, colWidths=list(widths), repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#122647")),
        ("GRID", (0,0), (-1,-1), 0.45, colors.HexColor("#ccd6e0")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, colors.HexColor("#f6f8fb")]),
        ("TOPPADDING", (0,0), (-1,-1), 6), ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(t)
    story.append(Spacer(1, 6))

heading("1. Project Summary")
para("MediCare AI is a full-stack Flask application that predicts cardiovascular disease risk from thirteen clinical measurements. It demonstrates how machine learning can be integrated with secure web authentication, a SQLite database, downloadable reports, and an optional image-analysis feature.")
subheading("System purpose")
bullets([
    "Convert structured health parameters into a Low Risk or High Risk classification.",
    "Provide rule-based, transparent recovery guidance for the predicted result.",
    "Store predictions securely per authenticated user and allow users to review history.",
    "Offer a simple educational interface suitable for a prototype or final-year project.",
    "Use a modular web architecture that can be expanded with real clinical data and medical integrations."
])
subheading("Project identity")
two_col_table(["Item", "Description"], [
    ("Application name", "MediCare AI — Disease Prediction System"),
    ("Main backend", "Flask 3.1.3 with a single-file application module"),
    ("Primary ML algorithm", "Random Forest Classifier"),
    ("Database", "SQLite through Python's sqlite3 module"),
    ("Frontend", "Jinja templates, HTML, CSS and JavaScript"),
    ("Deployment", "Docker, Docker Compose, Gunicorn and Procfile support")
])

heading("2. Problem Statement and Objectives")
para("Cardiovascular risk assessment commonly requires consideration of several interconnected measurements. Manual interpretation can be time-consuming, while access to a timely clinician review is not always available. The project addresses this gap by creating an accessible software demonstration that organizes inputs, produces a prediction, saves the result, and offers follow-up guidance.")
subheading("Problem statement")
bullets([
    "Users may find it difficult to understand combined clinical risk factors.",
    "Early awareness should not depend only on manual record review.",
    "A simple decision-support interface can improve education and encourage preventive consultation.",
    "Prediction records should remain isolated per user and available for later review.",
    "The prototype must clearly disclose that its output is not a medical diagnosis."
])
subheading("Objectives")
bullets([
    "Implement and persist a trained machine learning model.",
    "Validate all 13 required clinical inputs within medically plausible ranges.",
    "Authenticate users and associate every prediction with an account.",
    "Return an interpretable label, class probability and recovery suggestions.",
    "Generate a text-based PDF download containing prediction history.",
    "Provide a Docker-ready and environment-configurable deployment setup.",
    "Include an image-analysis demonstration without making it a substitute for image diagnostics."
])

heading("3. Functional Scope")
two_col_table(["Module", "Function"], [
    ("Registration", "Validates username, email and password, hashes password and creates a SQLite user."),
    ("Authentication", "Uses Flask sessions and password hashes for login, logout and route protection."),
    ("Prediction", "Accepts clinical features, normalizes them, executes the model and stores the response."),
    ("Symptom guidance", "Maps an optional symptom selection to educational reason and action text."),
    ("Dashboard", "Displays the latest prediction records and a user-specific summary."),
    ("History", "Lists stored predictions, allows record viewing and supports clearing records."),
    ("PDF export", "Generates a PDF report of the user's prediction history."),
    ("Image analysis", "Optionally sends uploaded images to Hugging Face or returns fallback guidance."),
])

heading("4. System Architecture")
subheading("End-to-end workflow")
para("The browser sends a request to Flask. Flask validates the session and input, transforms the clinical values using StandardScaler, and passes them to the Random Forest model. The model returns a class and probability. The application combines that result with rule-based guidance, stores it in SQLite, and renders a page or JSON response.")
architecture = [
    ["Layer", "Responsibilities"],
    ["Presentation", "Jinja HTML templates, CSS, JavaScript, pages and form interactions"],
    ["Application", "Flask routes, session handling, validation, API responses and error handling"],
    ["Machine Learning", "StandardScaler preprocessing and RandomForestClassifier prediction"],
    ["Persistence", "SQLite users and prediction tables, model .pkl files, uploaded image files"],
    ["External Service", "Optional Hugging Face Inference API for image caption or label extraction"],
]
t = Table([[Paragraph(c, styles["TableHead"] if r==0 else styles["TableCell"]) for c in row] for r,row in enumerate(architecture)], colWidths=[1.45*inch,4.55*inch])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#122647")),("GRID",(0,0),(-1,-1),0.45,colors.HexColor("#ccd6e0")),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f6f8fb")]),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
story += [t, Spacer(1,8)]

heading("5. Dataset and Machine Learning Model")
subheading("Dataset generation")
para("The training script creates 1,200 synthetic records by default because no external dataset is downloaded. It uses a fixed seed and clinically plausible relationships: age, blood pressure, cholesterol, chest-pain status, fasting blood sugar, exercise angina, oldpeak, vessel count and other factors contribute positively or negatively to risk. Gaussian noise increases variability, and the generated target is derived from the median of the synthetic risk score.")
subheading("Model pipeline")
bullets([
    "Features are separated from the target column and divided into 80% training and 20% testing data.",
    "Stratified train/test splitting preserves both target classes.",
    "StandardScaler is fitted on the training set and applied to both training and testing data.",
    "RandomForestClassifier uses 300 estimators, maximum depth 8, minimum 3 samples per leaf and a fixed random state.",
    "Accuracy and a classification report are printed after training.",
    "The fitted model and scaler are serialized using Joblib as disease_model.pkl and scaler.pkl."
])
subheading("Production limitation")
para("The project is trained on synthetic data rather than a validated medical dataset. Therefore, accuracy figures describe the generated data and cannot establish real-world clinical validity. For a production or research system, validated de-identified data, medical review, external validation, bias analysis and regulatory approval would be required.")

heading("6. Feature Specification")
feature_rows = [
    ("age", "Age", "29–78 in generation; 1–120 in API", "Integer or numeric value"),
    ("sex", "Sex indicator", "0–1", "Dataset commonly uses 0=female, 1=male"),
    ("cp", "Chest pain type", "0–3", "Categorical numeric code"),
    ("trestbps", "Resting blood pressure", "60–250", "Millimetres of mercury"),
    ("chol", "Serum cholesterol", "80–700", "Milligrams per decilitre"),
    ("fbs", "Fasting blood sugar >120", "0–1", "1 means elevated"),
    ("restecg", "Resting ECG result", "0–2", "Categorical numeric code"),
    ("thalach", "Maximum heart rate", "50–250", "Beats per minute"),
    ("exang", "Exercise-induced angina", "0–1", "1 means present"),
    ("oldpeak", "ST depression", "0–10", "Exercise relative to rest"),
    ("slope", "Slope of ST segment", "0–2", "Categorical numeric code"),
    ("ca", "Major vessels", "0–4", "Number from diagnostic result"),
    ("thal", "Thalassemia status", "0–3", "Categorical numeric code")
]
feature_data = [[Paragraph("Name",styles["TableHead"]),Paragraph("Meaning",styles["TableHead"]),Paragraph("Range",styles["TableHead"]),Paragraph("Note",styles["TableHead"])]]
for r in feature_rows:
    feature_data.append([Paragraph(str(v),styles["TableCell"]) for v in r])
ft = Table(feature_data, colWidths=[0.8*inch,1.55*inch,1.05*inch,2.6*inch], repeatRows=1)
ft.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#122647")),("GRID",(0,0),(-1,-1),0.45,colors.HexColor("#ccd6e0")),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f6f8fb")]),("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
story += [ft, Spacer(1,7)]

heading("7. Application Modules")
subheading("Authentication and account management")
para("Passwords are never stored as plain text. The application uses Werkzeug password hashing and password verification. During login, Flask stores only the user's database identifier in the session. Registration validates length and format, and SQLite's uniqueness constraint protects duplicate usernames and emails.")
subheading("Prediction engine")
para("The API requires all thirteen values, converts them to floats, validates ranges, rejects unexpected fields and symptom values are separately normalized. After scaling, the Random Forest returns one of two labels and a probability for the selected class. The probability is the model's confidence for the predicted class, not a guaranteed percentage of clinical risk.")
subheading("Recovery guidance")
para("General low- or high-risk guidance is supplemented with threshold-based tips for cholesterol, blood pressure, fasting blood sugar, exercise angina and age. Optional symptoms add reason and solution text. Every result includes a disclaimer stating that it is not a medical diagnosis.")
subheading("Prediction history")
para("The predictions table stores the original input JSON, selected risk label, probability, recovery payload and creation time. History routes filter records by user ID, preventing a user from viewing another account's records.")
subheading("Image-analysis module")
para("The upload route validates type and filename, saves an accepted image in the uploads directory and attempts analysis using a Hugging Face model when HUGGINGFACE_API_TOKEN is configured. If no token or usable response exists, the app returns placeholder soft-tissue guidance. Analysis may be saved as a history record.")

heading("8. Database Design")
subheading("users table")
two_col_table(["Column", "Purpose"], [
    ("id", "Primary key; automatically incremented integer."),
    ("username", "Unique login name."),
    ("email", "Unique account email address."),
    ("password_hash", "Werkzeug-generated password hash."),
    ("created_at", "UTC-style SQLite datetime generated by default.")
])
subheading("predictions table")
two_col_table(["Column", "Purpose"], [
    ("id", "Primary key for the prediction or image-analysis record."),
    ("user_id", "Foreign key linked to the users table; cascading deletion is configured."),
    ("input_data", "JSON text containing clinical features or image metadata."),
    ("risk_label", "Low Risk, High Risk or Image Analysis."),
    ("risk_probability", "Model probability or 0.0 for saved image analyses."),
    ("recovery_suggestions", "JSON text containing reason, solution and tips."),
    ("created_at", "Record creation timestamp.")
])

heading("9. API and Route Reference")
route_rows = [
    ("GET /", "Public", "Home page"), ("GET /health", "Public", "Liveness status"),
    ("GET /login, /register", "Public", "Authentication pages"),
    ("POST /login, /register", "Public", "Authenticate or create an account"),
    ("POST /logout", "Protected", "Clear the Flask session"),
    ("GET /dashboard", "Protected", "Latest predictions"),
    ("GET /history", "Protected", "Full prediction history"),
    ("GET /history/download", "Protected", "Download history PDF"),
    ("POST /history/clear", "Protected", "Delete prediction history for current user"),
    ("GET /predict", "Protected", "Prediction form"),
    ("POST /api/predict", "Protected", "Run risk prediction"),
    ("GET /api/predictions", "Protected", "List prediction history as JSON"),
    ("GET /api/predictions/<id>", "Protected", "Retrieve one owned record"),
    ("GET /image-check", "Protected", "Image upload page"),
    ("POST /api/image-analyze", "Protected", "Upload and analyse an image"),
    ("POST /api/save-analysis", "Protected", "Save an image result to history"),
]
route_data = [[Paragraph("Route",styles["TableHead"]),Paragraph("Access",styles["TableHead"]),Paragraph("Purpose",styles["TableHead"])]]
for r in route_rows:
    route_data.append([Paragraph(r[0],styles["TableCell"]),Paragraph(r[1],styles["TableCell"]),Paragraph(r[2],styles["TableCell"])])
rt = Table(route_data, colWidths=[2.25*inch,1.05*inch,2.7*inch], repeatRows=1)
rt.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#122647")),("GRID",(0,0),(-1,-1),0.45,colors.HexColor("#ccd6e0")),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#f6f8fb")]),("VALIGN",(0,0),(-1,-1),"TOP")]))
story += [rt, Spacer(1,7)]

heading("10. User Interface and Workflow")
subheading("Typical workflow")
bullets([
    "The user opens the application and registers or logs in.",
    "A protected dashboard provides access to prediction and history features.",
    "The prediction form collects thirteen clinical fields and an optional symptom.",
    "The system validates input and displays Low Risk or High Risk with confidence.",
    "It presents symptom insights, general guidance and threshold-based recommendations.",
    "The result is stored and appears in dashboard and history views.",
    "The user may download a PDF or clear prediction history."
])
subheading("Interface structure")
two_col_table(["Page", "Role"], [
    ("Home", "Introduction and entry to application features."),
    ("Login/Register", "Account access and account creation."),
    ("About/Contact", "Project information and support/contact content."),
    ("Dashboard", "Recent predictions and navigation."),
    ("Predict", "Clinical data entry form."),
    ("Result", "Risk label, probability and recommendations."),
    ("History", "Saved records and PDF/clear controls."),
    ("Image check", "Upload interface for image-analysis demonstration."),
    ("404", "Not-found fallback for browser pages.")
])

heading("11. Security and Validation")
subheading("Authentication and authorization")
bullets([
    "Protected web routes and APIs use a login_required decorator.",
    "Session data is cleared on logout and a new login resets the session.",
    "Database queries for history include user_id to isolate records.",
    "Passwords are hashed and verify through Werkzeugs secure helpers.",
    "The production deployment requires setting a strong SECRET_KEY environment variable."
])
subheading("Input controls")
bullets([
    "Required fields are checked for missing or empty values.",
    "Numeric values are converted safely and range checked.",
    "Unexpected JSON fields are rejected except for the symptom field.",
    "Image filenames are sanitized and only supported extensions are accepted.",
    "API and HTTP errors return controlled JSON or templates instead of exposing internals."
])
subheading("Security limitations")
para("The default secret key is suitable only for local development and must be replaced. SQLite and single-container deployment are appropriate for a prototype but would need hardening for production. Additional work should include CSRF protection, rate limiting, secure cookies, HTTPS, stronger file-upload isolation, structured audit logs and a managed relational database.")

heading("12. Deployment and Configuration")
subheading("Requirements")
para("The project uses Flask, scikit-learn, pandas, NumPy, Joblib, Gunicorn and python-dotenv. The Docker image is based on python:3.12-slim and installs GCC/build tools before Python dependencies.")
subheading("Local setup")
bullets([
    "Create a virtual environment and install requirements.txt.",
    "Run python train_model.py to regenerate synthetic data and model files.",
    "Initialize the database when needed by calling init_db() from app import context.",
    "Run python app.py for local development or Flask's development server.",
    "Open http://127.0.0.1:5000 by default."
])
subheading("Docker setup")
para("Docker Compose builds the application from the local directory, maps port 5000, sets a production-style environment and mounts the project directory. Gunicorn starts three workers and four threads in the container. The mount improves development iteration but may require a managed volume or immutable image for persistent production data.")
subheading("Environment variables")
two_col_table(["Variable", "Purpose"], [
    ("SECRET_KEY", "Strong session signing key; currently falls back to a development value."),
    ("HUGGINGFACE_API_TOKEN", "Optional Hugging Face API access token for image analysis."),
    ("HUGGINGFACE_MODEL", "Optional model identifier; defaults to nlpconnect/vit-gpt2-image-captioning."),
    ("FLASK_ENV / FLASK_APP", "Container/deployment hints for Flask and Gunicorn.")
])

heading("13. Testing and Known Constraints")
subheading("Test coverage")
para("The repository contains a basic pytest test that verifies the home page returns HTTP 200. test_api.py provides an end-to-end request sequence for registration, login, prediction and history using urllib and persistent cookies.")
subheading("Validation status")
para("A pytest attempt in the current workspace was unable to collect the basic test because the app module was not found from the workspace root's import path. This is an execution/import-path issue and can be resolved by running pytest from the single_file_app directory or configuring the test runner with that directory on PYTHONPATH. It does not indicate a result for the application's routes themselves.")
subheading("Recommended test expansion")
bullets([
    "Test registration validation and duplicate account errors.",
    "Test successful and failed login paths.",
    "Test protected routes without and with session authentication.",
    "Test every feature's missing, invalid and out-of-range cases.",
    "Test prediction model loading and probability output.",
    "Test history ownership and deletion isolation.",
    "Test image extension validation and upload failure states.",
    "Test 404, 405 and 500 handling with safe responses.",
    "Add CI coverage, linting and dependency vulnerability checks."
])
subheading("Known constraints")
bullets([
    "Synthetic data is not suitable for clinical validation.",
    "The model does not explain individual predictions through SHAP or feature importance.",
    "The PDF exporter is a basic text PDF implementation rather than a rich reporting engine.",
    "Image analysis is heuristic or externally generated and is not a medical image diagnosis.",
    "SQLite is a prototype database and can be limited under high concurrency.",
    "The app has no formal privacy policy, consent flow or audit trail."
])

heading("14. Advantages, Limitations and Future Enhancements")
subheading("Advantages")
bullets([
    "Complete end-to-end demonstration from input to stored result.",
    "Low-cost, local setup and Docker deployment options.",
    "Transparent rule-based guidance alongside machine learning output.",
    "User history and account isolation.",
    "Easy to demonstrate, modify and extend for academic use.",
    "Clear separation of model artifacts, database and web routes."
])
subheading("Limitations")
bullets([
    "No access to a clinically validated real patient dataset.",
    "Risk probabilities are tied to the synthetic generated distribution.",
    "No clinical monitoring, electronic-health-record integration or professional review.",
    "No advanced privacy, CSRF, rate-limit or role-based access controls.",
    "Image-analysis fallback is not diagnostic and the external API is optional.",
    "The app's UX and APIs require more comprehensive usability and accessibility testing."
])
subheading("Future scope")
bullets([
    "Train and externally validate with approved real-world datasets.",
    "Add model calibration, uncertainty estimates and explainability charts.",
    "Integrate role-based access for patients, doctors and administrators.",
    "Move from SQLite to PostgreSQL and store uploaded files in secure object storage.",
    "Add REST API documentation, OpenAPI, rate limiting and audit logging.",
    "Build longitudinal monitoring and trend visualization.",
    "Support encrypted reports and electronic health record standards.",
    "Implement clinician review workflows and emergency escalation flags.",
    "Add multilingual interfaces and accessibility compliance.",
    "Complete medical-device or clinical-validation review before any real deployment."
])

heading("15. Conclusion")
para("MediCare AI successfully demonstrates how a Flask web application can combine authentication, database management, machine-learning inference and practical history features in a healthcare-themed project. It is structured clearly enough to support an academic presentation, extension, and deployment exercise.")
para("The main technical conclusion is that the model pipeline is complete: a synthetic dataset is generated or supplied, data is scaled, a Random Forest is trained and serialized, and Flask loads and uses it for predictions. The application also adds transparent guidelines and an image-analysis demonstration. However, the system's clinical limitations must remain explicit. Real-world use would require validated data, professional oversight, security hardening and formal regulatory evaluation.")

story += [Spacer(1,14), Table([[Paragraph("End of Report", styles["CoverSub"])]], colWidths=[6*inch], hAlign="CENTER", style=TableStyle([("BOX",(0,0),(-1,-1),0.5,colors.HexColor("#1b7ac5")),("TOPPADDING",(0,0),(-1,-1),12),("BOTTOMPADDING",(0,0),(-1,-1),12)]))]

def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#122647"))
    canvas.rect(0, A4[1]-0.28*inch, A4[0], 0.28*inch, stroke=0, fill=1)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#7a8391"))
    canvas.drawString(0.65*inch, 0.38*inch, "MediCare AI — Detailed Project Report")
    canvas.drawRightString(A4[0]-0.65*inch, 0.38*inch, f"Page {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(OUTPUT, pagesize=A4, rightMargin=0.65*inch, leftMargin=0.65*inch, topMargin=0.55*inch, bottomMargin=0.55*inch, title="MediCare AI — Disease Prediction System Detailed Project Report", author="Project Documentation")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(OUTPUT)
