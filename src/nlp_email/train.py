import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import os

def main():
    df = pd.read_csv("data/sample_emails.csv")
    X = (df["subject"].fillna("") + " " + df["body"].fillna("")).values
    y = df["intent"].values

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

    pipe = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1,2), min_df=1)),
        ("clf", LogisticRegression(max_iter=2000))
    ])
    pipe.fit(Xtr, ytr)
    preds = pipe.predict(Xte)
    print(classification_report(yte, preds))

    os.makedirs("models", exist_ok=True)
    joblib.dump(pipe, "models/model.joblib")
    print("Saved model to models/model.joblib")

if __name__ == "__main__":
    main()
