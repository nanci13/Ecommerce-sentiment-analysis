 E-Commerce Sentiment Analysis System

A full-stack web application for real-time sentiment analysis of customer reviews using multiple NLP models — VADER, TextBlob, and Naive Bayes — with user authentication, analytics dashboard, and a built-in chatbot.


🚀 Features


Multi-model Sentiment Analysis — compares VADER, TextBlob, and Naive Bayes results side by side
Multilingual Support — auto-detects and translates non-English text using Google Translate
User Authentication — secure register/login system with hashed passwords (Flask-Login + Werkzeug)
Analytics Dashboard — visualizes sentiment trends over time with charts
Built-in Chatbot — rule-based conversational assistant
SQLite Database — stores all user comments and results
History Tracking — view all past analyses with timestamps



🛠 Tech Stack

LayerTechnologyBackendPython, Flask, Flask-SQLAlchemy, Flask-LoginNLP ModelsVADER (NLTK), TextBlob, Naive Bayes (Scikit-learn)TranslationGoogle Translate API (googletrans)DatabaseSQLiteFrontendHTML, CSS, JavaScript, Chart.jsSecurityWerkzeug password hashing


📁 Project Structure

sentiment_dashboard/
├── app.py                  # Main Flask application
├── requirements.txt        # Dependencies
├── templates/
│   ├── base.html           # Base template
│   ├── index.html          # Home / input page
│   ├── result.html         # Sentiment result page
│   ├── dashboard.html      # Analytics dashboard
│   ├── chatbot.html        # Chatbot interface
│   ├── login.html          # Login page
│   └── register.html       # Registration page
├── static/
│   ├── css/style.css       # Styling
│   ├── js/chart.js         # Chart visualizations
│   └── results.csv         # Sample results data
└── models/
    ├── train_nb.py         # Naive Bayes training script
    └── nb_model.pkl        # Saved Naive Bayes model


⚙️ How to Run

1. Clone the repository

bashgit clone https://github.com/nanci13/sentiment-analysis-ecommerce.git
cd sentiment-analysis-ecommerce

2. Install dependencies

bashpip install -r requirements.txt

3. Download NLTK data

pythonimport nltk
nltk.download('vader_lexicon')

4. Run the app

bashpython app.py

5. Open in browser

http://localhost:5000


🧠 How It Works


User registers and logs in securely
Enters a review or comment (any language)
App auto-detects language and translates to English if needed
Three models analyze the text simultaneously:

VADER — rule-based, uses compound score
TextBlob — polarity-based analysis (instaed of robrta as it was ging a hardware problem)
Naive Bayes — probabilistic ML classifier



Results saved to SQLite database
Dashboard visualizes trends over time



📊 Models Used

ModelTypeApproachVADERRule-basedCompound sentiment score (≥0.05 positive, ≤-0.05 negative)TextBlobLexicon-basedPolarity score (-1 to 1)Naive BayesML ClassifierProbabilistic text classification


👩‍💻 Author

Nanci Rawat


GitHub: github.com/nanci13
LinkedIn: linkedin.com/in/nanci-rawat-628b80276
Email: nancirawat2006@gmail.com



📜 License

This project is open source and available for educational purposes.
