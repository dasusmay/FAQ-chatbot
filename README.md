# CodeAlpha_FAQChatbot

An AI-powered FAQ chatbot built with **Flask**, **NLTK**, and **scikit-learn** — created for the CodeAlpha Artificial Intelligence Internship (Task 2).

## ✨ Features
- Simple, friendly chat UI with quick-reply suggestion chips
- NLP preprocessing pipeline: lowercasing, tokenization, stopword removal, lemmatization (NLTK)
- Matches user questions to the most relevant FAQ using **TF-IDF vectorization + cosine similarity** (scikit-learn)
- Returns a confidence score and the matched FAQ question for transparency
- Graceful fallback response when no FAQ is similar enough to the user's query
- Easily extendable FAQ knowledge base (`faqs.json`)

## 🛠️ Tech Stack
- **Backend:** Python, Flask
- **NLP:** NLTK (tokenization, stopwords, lemmatization)
- **Similarity Matching:** scikit-learn (TfidfVectorizer, cosine_similarity)
- **Frontend:** HTML, CSS, JavaScript (vanilla, fetch API)

## 📂 Project Structure
```
CodeAlpha_FAQChatbot/
│── app.py              # Flask backend (routes: /, /chat)
│── nlp_engine.py        # Preprocessing + TF-IDF/cosine similarity matching
│── faqs.json            # FAQ knowledge base (question/answer pairs)
│── setup_nltk.py         # One-time script to download required NLTK data
│── requirements.txt
│── templates/
│     └── index.html     # Chat UI
│── static/
│     ├── style.css
│     └── script.js
└── README.md
```

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/CodeAlpha_FAQChatbot.git
   cd CodeAlpha_FAQChatbot
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Download required NLTK data (one-time setup):
   ```bash
   python setup_nltk.py
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open your browser at:
   ```
   http://127.0.0.1:5001
   ```

## 📌 How It Works
1. All FAQ questions are preprocessed once at startup (cleaned, tokenized, lemmatized) and converted into TF-IDF vectors.
2. When a user sends a message, it goes through the same preprocessing pipeline and is converted into a TF-IDF vector.
3. Cosine similarity is computed between the user's query vector and every FAQ question vector.
4. The FAQ with the highest similarity score is returned as the answer, along with a confidence score.
5. If the best match's confidence is below a threshold (0.25), the bot asks the user to rephrase instead of guessing.

## ✏️ Customizing the FAQs
Add or edit entries in `faqs.json` — each entry is a simple `{"question": "...", "answer": "..."}` object. The matching index rebuilds automatically on app start.

## 🎓 Internship
This project was built as part of the **CodeAlpha Artificial Intelligence Internship**.

- Website: www.codealpha.tech
