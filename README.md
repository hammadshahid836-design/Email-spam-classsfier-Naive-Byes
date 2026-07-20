# Email / SMS Spam Classifier App

A simple, interactive web app that classifies a message as **Spam** or **Not Spam**, built with **Streamlit** and a **Scikit-learn** ML model trained on the classic SMS Spam Collection dataset.

## 🎯 What it does

Paste any email or SMS text into the app, hit **Predict**, and it tells you instantly whether the message is spam — powered by NLP preprocessing (tokenization, stopword removal, stemming) and a TF-IDF + classifier pipeline.

## 📁 Project Structure

```
email-spam-classifier-app/
├── app.py              # Streamlit app — UI + prediction logic
├── model.pkl           # Trained classification model
├── Vectorizer.pkl       # Fitted TF-IDF vectorizer
├── spam.csv            # Training dataset (SMS Spam Collection)
├── requirements.txt    # Python dependencies
└── README.md
```

## 🛠️ How it works

1. **Text preprocessing** (`transform_text` in `app.py`):
   - Lowercasing
   - Tokenization (NLTK)
   - Removing non-alphanumeric tokens and stopwords
   - Stemming (Porter Stemmer)
2. **Vectorization** — the cleaned text is transformed using a pre-fitted `TfidfVectorizer` (`Vectorizer.pkl`)
3. **Prediction** — the vectorized input is passed to a trained classifier (`model.pkl`) which outputs `1` (Spam) or `0` (Not Spam)

## 🚀 Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/email-spam-classifier-app.git
   cd email-spam-classifier-app
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) and start testing messages.

> **Note:** On first run, the app automatically downloads the required NLTK resources (`stopwords`, `punkt`).

## 📊 Dataset

The model was trained on the [SMS Spam Collection dataset](https://archive.ics.uci.edu/dataset/228/sms+spam+collection), a set of ~5,500 labeled SMS messages (`ham` = not spam, `spam` = spam).

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
