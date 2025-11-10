# vectorize_utils.py
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
import pandas as pd

def get_count_matrix(texts, max_features=5000):
    """Return the count matrix and feature names"""
    vectorizer = CountVectorizer(
        lowercase=True,
        stop_words='english',
        min_df=1,
        max_features=max_features
    )
    counts = vectorizer.fit_transform(texts)
    features = vectorizer.get_feature_names_out()
    df_counts = pd.DataFrame(counts.toarray(), columns=features)
    return df_counts, vectorizer

def get_tfidf_matrix(counts):
    """Return the TF-IDF matrix as a DataFrame"""
    transformer = TfidfTransformer()
    tfidf = transformer.fit_transform(counts)
    df_tfidf = pd.DataFrame(tfidf.toarray())
    return df_tfidf, transformer
