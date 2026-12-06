# Research plan
Question: How do TF-IDF classifiers compare on a labeled phishing email corpus?

Compare logistic regression, multinomial naive Bayes and random forest on a fixed stratified holdout. Fit TF-IDF on training only. Remove exact normalized duplicates and conflicting labels before splitting. Report per-class precision, recall, F1, ROC-AUC and confusion matrices. Inspect logistic regression coefficients as global feature associations, not causal explanations. Random holdout is exploratory; future work requires campaign-grouped and temporal evaluation, near-duplicate auditing and external validation. No empirical results yet.
