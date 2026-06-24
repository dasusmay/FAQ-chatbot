"""
NLP engine for the FAQ chatbot.
Handles text preprocessing (tokenizing, lowercasing, stopword removal,
lemmatization) and matches a user's question to the most similar FAQ
using TF-IDF vectorization + cosine similarity.
"""

import json
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Ensure required NLTK data is available
for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet"]:
    try:
        nltk.data.find(f"tokenizers/{pkg}") if "punkt" in pkg else nltk.data.find(f"corpora/{pkg}")
    except LookupError:
        nltk.download(pkg, quiet=True)

LEMMATIZER = WordNetLemmatizer()
STOP_WORDS = set(stopwords.words("english"))


def preprocess(text: str) -> str:
    """Lowercase, tokenize, remove punctuation/stopwords, and lemmatize."""
    text = text.lower()
    tokens = word_tokenize(text)
    cleaned = [
        LEMMATIZER.lemmatize(tok)
        for tok in tokens
        if tok not in string.punctuation and tok not in STOP_WORDS and tok.isalpha()
    ]
    return " ".join(cleaned)


class FAQChatbot:
    def __init__(self, faq_path: str):
        with open(faq_path, "r", encoding="utf-8") as f:
            self.faqs = json.load(f)

        self.questions = [item["question"] for item in self.faqs]
        self.answers = [item["answer"] for item in self.faqs]

        # Preprocess all FAQ questions once at startup
        self.processed_questions = [preprocess(q) for q in self.questions]

        # Fit a TF-IDF vectorizer on the FAQ question corpus
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.processed_questions)

    def get_response(self, user_query: str, threshold: float = 0.25):
        """
        Match the user's query against the FAQ corpus using cosine similarity
        on TF-IDF vectors. Returns the best matching answer, or a fallback
        message if nothing is similar enough.
        """
        if not user_query.strip():
            return {
                "answer": "Please type a question so I can help you.",
                "matched_question": None,
                "confidence": 0.0,
            }

        processed_query = preprocess(user_query)
        if not processed_query:
            return {
                "answer": "I couldn't understand that. Could you rephrase your question?",
                "matched_question": None,
                "confidence": 0.0,
            }

        query_vec = self.vectorizer.transform([processed_query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()

        best_idx = similarities.argmax()
        best_score = float(similarities[best_idx])

        if best_score < threshold:
            return {
                "answer": (
                    "I'm not sure I understand. Could you rephrase your question? "
                    "You can ask me about internship duration, tasks, certificates, "
                    "submissions, GitHub, LinkedIn posting, or contact details."
                ),
                "matched_question": None,
                "confidence": round(best_score, 3),
            }

        return {
            "answer": self.answers[best_idx],
            "matched_question": self.questions[best_idx],
            "confidence": round(best_score, 3),
        }
