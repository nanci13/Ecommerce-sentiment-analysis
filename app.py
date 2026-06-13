from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from nltk.sentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
from googletrans import Translator
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# ----------------- App Setup -----------------
app = Flask(__name__)
app.config['SECRET_KEY'] = 'secretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sentiment.db'
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

# ----------------- Models -----------------
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    comment = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    vader = db.Column(db.String(10))
    textblob = db.Column(db.String(10))
    nb = db.Column(db.String(10))

with app.app_context():
    db.create_all()


# ----------------- Login Manager -----------------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ----------------- Models for Sentiment -----------------
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()
translator = Translator()
vectorizer = CountVectorizer()
nb_model = MultinomialNB()

# Simple Naive Bayes training on small dataset
train_comments = ["I love this!", "I hate this!", "This is okay"]
train_labels = ["positive", "negative", "neutral"]
X_train = vectorizer.fit_transform(train_comments)
nb_model.fit(X_train, train_labels)

# ----------------- Routes -----------------
@app.route("/")
@login_required
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
@login_required
def analyze():
    comment = request.form.get("comment")
    # Detect language
    lang_detect = translator.detect(comment).lang
    translated = comment
    if lang_detect != "en":
        translated = translator.translate(comment, dest="en").text

    # VADER
    score = sia.polarity_scores(translated)
    if score['compound'] >= 0.05:
        vader_result = "positive"
    elif score['compound'] <= -0.05:
        vader_result = "negative"
    else:
        vader_result = "neutral"

    # TextBlob
    tb_score = TextBlob(translated).sentiment.polarity
    if tb_score > 0:
        textblob_result = "positive"
    elif tb_score < 0:
        textblob_result = "negative"
    else:
        textblob_result = "neutral"

    # Naive Bayes
    nb_vector = vectorizer.transform([translated])
    nb_result = nb_model.predict(nb_vector)[0]

    # Save to DB
    new_comment = Comment(
        user_id=current_user.id,
        comment=comment,
        vader=vader_result,
        textblob=textblob_result,
        nb=nb_result
    )
    db.session.add(new_comment)
    db.session.commit()

    return render_template("result.html", comment=comment,
                           vader=vader_result,
                           textblob=textblob_result,
                           nb=nb_result,
                           lang=lang_detect)

# ----------------- Dashboard -----------------
@app.route("/dashboard")
@login_required
def dashboard():
    comments = Comment.query.filter_by(user_id=current_user.id).order_by(Comment.date).all()
    
    stats = {"positive":0, "negative":0, "neutral":0}
    for c in comments:
        if c.vader in stats:
            stats[c.vader] += 1

    timeline_labels = [c.date.strftime("%Y-%m-%d %H:%M") for c in comments]
    timeline_values = [1 if c.vader=="positive" else -1 if c.vader=="negative" else 0 for c in comments]

    return render_template(
        "dashboard.html",
        stats=stats,
        comments=comments,
        timeline_labels=timeline_labels,
        timeline_values=timeline_values
    )

# ----------------- Chatbot -----------------
@app.route("/chatbot", methods=["GET", "POST"])
@login_required
def chatbot():
    response = None
    user_input = None
    if request.method == "POST":
        user_input = request.form.get("message")
        msg = user_input.lower()
        if "hello" in msg or "hi" in msg:
            response = "Hello! How are you feeling today?"
        elif "sad" in msg or "depressed" in msg:
            response = "I'm here for you. Remember to take deep breaths and stay positive!"
        elif "happy" in msg or "good" in msg:
            response = "That's great to hear! Keep smiling 😊"
        elif "bye" in msg:
            response = "Goodbye! Take care!"
        else:
            response = "Hmm, I see. Can you tell me more?"
    return render_template("chatbot.html", response=response, user_input=user_input)

# ----------------- Authentication -----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password", "danger")
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        hashed_password = generate_password_hash(password)
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful. Please login.", "success")
        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
