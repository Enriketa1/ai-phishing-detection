# Beyond Accuracy

**Evaluating Cross-Dataset Generalization and Data Leakage in NLP-Based Email Classification**

Enriketa Hoxha | Independent research | December 2026

**Published preprint — not peer reviewed.**

Zenodo (December 6, 2026), version 1.0: [10.5281/zenodo.24910901](https://doi.org/10.5281/zenodo.24910901)

[Read the paper (PDF)](phishing_revised_preprint.pdf) · [Manuscript](phishing_revised_manuscript.md) · [Publication status](reports/PUBLICATION_STATUS.md)

## Research question
How well do NLP-based email classifiers transfer to unseen historical email sources, and how does normalized-template overlap exclusion affect performance?

## Methodology
Five curated corpora, 76,410 input records and 73,997 unique normalized texts. Training-only unigram TF-IDF (15,000 features), logistic regression and multinomial naive Bayes. Stratified pooled holdout and four source holdouts with exact and template overlap exclusion.

## Saved experimental results

| Model | Pooled F1 | Mean source-holdout F1 after template exclusion |
|---|---:|---:|
| Logistic regression | 0.9863 | 0.8059 |
| Multinomial naive Bayes | 0.9737 | 0.6813 |

![F1 comparison](phishing_f1_comparison.png)

These descriptive results suggest source-dependent performance. The supplied labels are not independently validated phishing ground truth.

## Research artifacts
- [Pooled experiment](phishing_experiment.py) and [saved results](phishing_results.json)
- [Cross-source experiment](phishing_cross_dataset.py), [remaining runs](phishing_cross_remaining.py) and [saved results](phishing_cross_complete.json)
- [Template audit](phishing_near_audit.py) and [audit output](phishing_near_audit.json)
- [Sensitivity analysis](phishing_sensitivity.py) and [saved results](phishing_sensitivity_final.json)
- [Dataset provenance](data/PROVENANCE.md)

## Reproducibility and limitations
Saved outputs have not been independently rerun. Source labels, upstream rights and conference reference metadata require further verification. No temporal or campaign-grouped evaluation, novelty claim or deployment-readiness claim is made. AI assistance was used in implementation and drafting. Raw emails are not redistributed. Consult the manuscript for the full methodology.

## Earlier prototype
The separate `src/evaluate.py` and `app.py` implement an earlier prototype with a different input schema and model set, including random forest. They do not reproduce the manuscript. See [prototype data requirements](data/README.md).

## Dataset
[Phishing Email Curated Datasets (Zenodo)](https://doi.org/10.5281/zenodo.8339691). This DOI identifies the dataset, not this research manuscript.
