# Spam Email Detection
This project classifies emails as Spam or Ham (non-spam) using the email subject and body. Text is converted into character-level TF-IDF features and classified with Multinomial Naive Bayes. A Streamlit app lets users enter the subject and text of an English email and see the prediction with its confidence score.

Features: email subject (metadata) and body text. English only.

## Datasets
- [Enron Spam](https://github.com/MWiechmann/enron_spam_data)
- [SpamAssassin corpus](https://www.npmjs.com/package/@stdlib/datasets-spam-assassin)

## Test results (Spam F1)
| Source | F1 |
|---|---|
| Enron | 0.987 |
| SpamAssassin | 0.934 |

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

To retrain, run `final_project.ipynb` on Google Colab (it downloads the data).

## Demo
[Live App](https://spam-email-detection-c792nqgrwoe44jj87fvdzg.streamlit.app/)

## Team members
- Eman Mohammed: data analysis, model training, Streamlit app, documentation.
