import nltk
import string
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download required resources
nltk.download('punkt')
nltk.download('punkt_tab')

# Load data
with open("data.txt", "r", encoding="utf-8") as f:
    corpus = f.read().lower()

sent_tokens = nltk.sent_tokenize(corpus)

def preprocess(text):
    return text.lower().translate(str.maketrans('', '', string.punctuation))

def chatbot_response(user_input):
    user_input = preprocess(user_input)
    sent_tokens.append(user_input)

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform(sent_tokens)

    similarity = cosine_similarity(tfidf[-1], tfidf[:-1])
    index = similarity.argsort()[0][-1]
    score = similarity[0][index]

    sent_tokens.pop()

    if score == 0:
        return "Sorry, I don't understand that."
    else:
        return sent_tokens[index]
