# Spam Email Detection
Classifies emails as Spam or Ham using character TF-IDF + Multinomial Naive Bayes, with a Streamlit app. English text only.

## Dataset
- [Enron Spam](https://github.com/MWiechmann/enron_spam_data) -> `data/enron_spam_data.csv`
- Optional (not used in the current model): [Arabic Spam and Ham Tweets](https://data.mendeley.com/datasets/86x733xkb8)

## Run locally
    pip install -r requirements.txt
    jupyter notebook final_project.ipynb   # optional: retrain (the trained model is included)
    streamlit run app.py

## Demo
Not deployed yet.
