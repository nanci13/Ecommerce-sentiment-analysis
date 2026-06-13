import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Simple training data
texts = ["I love this product", "This is terrible", "Absolutely fantastic",
         "Worst experience ever", "Very happy with it", "Not good at all"]
labels = ["positive", "negative", "positive", "negative", "positive", "negative"]

# Vectorize
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Train Naive Bayes
nb = MultinomialNB()
nb.fit(X, labels)

# Save model
with open("models/nb_model.pkl", "wb") as f:
    pickle.dump((vectorizer, nb), f)

print("Naive Bayes model saved!")
