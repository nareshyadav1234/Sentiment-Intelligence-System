import pandas as pd
import pickle
import time
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

def train_sentiment_model():
    print("🚀 System: Initializing IMDB Dataset Loading...")
    start_time = time.time()

    try:
        # Loading the massive 50K IMDB dataset
        dataset = pd.read_csv('IMDB Dataset.csv')
        
        # Data Preprocessing: Removing null values for better accuracy
        dataset = dataset.dropna()
        
        X = dataset['review']
        y = dataset['sentiment']
        
        print(f"📊 Dataset Status: {len(dataset)} records loaded successfully.")

        # Text Vectorization using TF-IDF (Term Frequency-Inverse Document Frequency)
        # This converts human language into mathematical vectors for the AI
        vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
        X_vectorized = vectorizer.fit_transform(X)

        # Initializing the Machine Learning Model (Multinomial Naive Bayes)
        print("🤖 AI: Training the Sentiment Engine...")
        model = MultinomialNB()
        model.fit(X_vectorized, y)

        # Exporting the trained brain into binary files (.pkl)
        with open('model/sentiment_model.pkl', 'wb') as model_file:
            pickle.dump(model, model_file)
        with open('model/vectorizer.pkl', 'wb') as vectorizer_file:
            pickle.dump(vectorizer, vectorizer_file)

        execution_time = round(time.time() - start_time, 2)
        print(f"✅ Success: Model optimized and saved in {execution_time}s.")

    except Exception as e:
        print(f"❌ Critical Error: {str(e)}")

if __name__ == "__main__":
    train_sentiment_model()