import streamlit as st 
import pickle
import string
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer
nltk.download('stopwords')

nltk.download('punkt')

ps = PorterStemmer()

def transform_text(text):
    # Convert text to lowercase
    text = text.lower()
    
    # Tokenize the text
    text = nltk.word_tokenize(text)
    
    # Initialize an empty list to store filtered words
    y = []
    
    # First loop: Keep only alphanumeric characters
    for i in text:
        if i.isalnum():
            y.append(i)
    text = y[:]
    # Clear y for the next step (optional, depending on intent)
    y.clear()
    
    # Second loop: Remove stopwords and punctuation
    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()
    
    # Third loop: Stemming
    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)

tfidf = pickle.load(open('Vectorizer.pkl', 'rb'))
model = pickle.load(open('model.pkl', 'rb'))

st.title("Email and Spam Classifier")

input_sms = st.text_area("Enter the message here ")
if st.button('Predict'):
 # Preprocesses
 transformed_sms = transform_text(input_sms)
 # Vectorize
 vec_input = tfidf.transform([transformed_sms])
 # Predict
 result = model.predict(vec_input)
 # Display
 if result == 1 :
  st.header("Spam")

 else : 
     st.header("Not Spam")



