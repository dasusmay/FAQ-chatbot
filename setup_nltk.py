"""
Run this once after installing requirements to download the NLTK data
needed by nlp_engine.py (tokenizer, stopwords, lemmatizer corpus).
"""
import nltk

for pkg in ["punkt", "punkt_tab", "stopwords", "wordnet"]:
    nltk.download(pkg)

print("All required NLTK data downloaded successfully.")
