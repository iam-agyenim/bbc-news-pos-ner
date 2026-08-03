import pandas as pd
import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

def processed_text(data):

    data['Lowercase'] = data['title'].str.lower()

    data['Cleaned'] = data['Lowercase'].str.replace(r'[^\w\s]', '', regex=True)

    en_stopwords = stopwords.words('english')
    en_stopwords.remove('not')

    data['Cleaned_stopwords'] = data['Cleaned'].apply(
        lambda x: " ".join([word for word in x.split() if word not in en_stopwords])
    )

    data['tokenized_words'] = data['Cleaned_stopwords'].apply(word_tokenize)

    data['lemmatized_words'] = data['tokenized_words'].apply(
        lambda x: [WordNetLemmatizer().lemmatize(word) for word in x]
    )

    return data   