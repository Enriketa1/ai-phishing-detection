import argparse
import hashlib
import json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, ConfusionMatrixDisplay
import joblib

def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv")
    p.add_argument("--out", default="results")
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(args.csv, usecols=["text", "label"]).dropna()
    df["label"] = pd.to_numeric(df["label"], errors="raise")
    if not set(df.label.unique()) == {0, 1}:
        raise ValueError("Expected both binary labels: 0 legitimate, 1 phishing")
    df["text"] = df.text.astype(str).str.lower().str.replace(r"\s+", " ", regex=True).str.strip()
    df = df[df.text != ""]
    before = len(df)
    conflicts = df.groupby("text").label.transform("nunique") > 1
    df = df[~conflicts].drop_duplicates("text")
    xtr, xte, ytr, yte = train_test_split(df.text, df.label, test_size=.2, random_state=42, stratify=df.label)
    assert not set(xtr) & set(xte)
    models = {"logistic": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
              "naive_bayes": MultinomialNB(),
              "random_forest": RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1, class_weight="balanced")}
    report = {"sha256": hashlib.sha256(Path(args.csv).read_bytes()).hexdigest(), "removed_conflicts_and_duplicates": before-len(df), "train": len(xtr), "test": len(xte), "models": {}}
    for name, estimator in models.items():
        pipe = make_pipeline(TfidfVectorizer(ngram_range=(1,2), min_df=2, max_features=30000, strip_accents="unicode"), estimator)
        pipe.fit(xtr, ytr)
        pred = pipe.predict(xte)
        report["models"][name] = {"classification": classification_report(yte, pred, output_dict=True, zero_division=0), "roc_auc": roc_auc_score(yte, pipe.predict_proba(xte)[:,1])}
        ConfusionMatrixDisplay.from_predictions(yte, pred)
        plt.savefig(out / f"{name}_confusion.png", bbox_inches="tight")
        plt.close()
        if name == "logistic":
            joblib.dump(pipe, out / "logistic.joblib")
            terms = pipe[0].get_feature_names_out()
            weights = pipe[1].coef_[0]
            report["logistic_top_positive_features"] = [{"term": str(terms[i]), "weight": float(weights[i])} for i in weights.argsort()[-20:][::-1]]
    (out / "metrics.json").write_text(json.dumps(report, indent=2))
if __name__ == "__main__":
    main()
