# AI-Powered Phishing Detection Using NLP

Research prototype comparing TF-IDF logistic regression, multinomial naive Bayes and random forest for binary phishing email classification.

## Reproduce
```bash
pip install -r requirements.txt
python src/evaluate.py data/emails.csv
streamlit run app.py
```
Input CSV: `text,label`, where 0 = legitimate and 1 = phishing. See [dataset requirements](data/README.md).

## Methodology
Exact normalized duplicates and conflicting labels are removed before a stratified 80/20 split. TF-IDF is fitted only on training data. Outputs include per-class metrics, ROC-AUC, confusion matrices and logistic regression feature weights. See [research plan](reports/RESEARCH_PLAN.md).

## Status and limitations
Implementation draft; dataset acquisition, execution and validation pending. No empirical results claimed. Random split does not eliminate campaign or temporal leakage. Never use predictions as a standalone security verdict. Do not publish private emails or untrusted serialized models.
