import pandas as pd
import joblib
import re
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Initialize Sastrawi
stemmer_factory = StemmerFactory()
stemmer = stemmer_factory.create_stemmer()

stopword_factory = StopWordRemoverFactory()
stopword_remover = stopword_factory.create_stop_word_remover()

def preprocess_text(text):
    """
    Cleans and preprocesses text:
    1. Lowercase
    2. Remove non-alphanumeric
    3. Remove stopwords
    4. Stemming
    """
    if not isinstance(text, str):
        return ""
    
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = stopword_remover.remove(text)
    text = stemmer.stem(text)
    return text

def train_model(csv_path, model_path='models/model.pkl', vectorizer_path='models/vectorizer.pkl'):
    """
    Trains a Naive Bayes model from a CSV file.
    Expected CSV columns: 'Kronologi Kejadian', 'Label Pasal'
    """
    try:
        df = pd.read_csv(csv_path)
        df.columns = df.columns.str.strip()
        
        # Basic validation
        if 'Kronologi Kejadian' not in df.columns or 'Label Pasal' not in df.columns:
            raise ValueError("CSV must contain 'Kronologi Kejadian' and 'Label Pasal' columns")

        print("Preprocessing data... (this might take a while)")
        df['processed_text'] = df['Kronologi Kejadian'].apply(preprocess_text)
        
        X = df['processed_text']
        y = df['Label Pasal']
        
        # Create Pipeline
        model = make_pipeline(TfidfVectorizer(), MultinomialNB())
        
        # Train
        model.fit(X, y)
        
        # Save
        joblib.dump(model, model_path)
        print(f"Model saved to {model_path}")
        
        return True, "Training successful"
        
    except Exception as e:
        print(f"Error training model: {e}")
        return False, str(e)

def load_model(model_path='models/model.pkl'):
    try:
        model = joblib.load(model_path)
        return model
    except:
        return None

def predict_article(text, model):
    """
    Predicts the top 3 articles for the given text.
    Returns a list of dicts: [{'pasal': '...', 'confidence': '...'}, ...]
    """
    processed = preprocess_text(text)
    
    if model is None:
        return []

    # Get probabilities
    probs = model.predict_proba([processed])[0]
    classes = model.classes_
    
    # Sort by probability
    sorted_indices = probs.argsort()[::-1]
    
    results = []
    for i in range(min(3, len(classes))):
        idx = sorted_indices[i]
        results.append({
            'pasal': classes[idx],
            'confidence': round(probs[idx] * 100, 2)
        })
        
    return results

if __name__ == "__main__":
    # Test run
    print("Testing model engine...")
    csv_file = "data_kronologi_hukum.csv"
    success, msg = train_model(csv_file)
    if success:
        model = load_model()
        test_text = "Motor saya hilang diambil orang di parkiran"
        print(f"Test Prediction for '{test_text}':")
        print(predict_article(test_text, model))
