# Beyond Accuracy: Evaluating Cross-Dataset Generalization and Data Leakage in NLP-Based Email Classification
**Research manuscript — revised draft for author review | December 2026**
## Abstract
This exploratory study examines whether high within-collection email classification performance transfers across historical email corpora. Five curated CSV files contain 76,410 records, reduced to 73,997 unique normalized texts. Logistic regression and multinomial naive Bayes achieve pooled holdout F1 scores of 0.9863 and 0.9737, respectively. Across four held-out sources, after exact and normalized-template overlap removal, mean F1 is 0.8059 and 0.6813. These descriptive results suggest source-dependent performance; supplied binary labels are not independently validated phishing ground truth.
## 1. Introduction
Email classifiers may learn source-specific vocabulary, collection artifacts and recurring templates. A pooled random split can therefore overstate transfer to unseen sources. This study asks how performance changes under source holdout and whether additional template exclusion materially changes that comparison. It is an exploratory benchmark, not a claim of novel algorithms or deployment readiness.
## Related work
Kapoor and Narayanan (2023) discuss leakage as a threat to reproducibility in machine-learning science. This motivates separating source holdouts from pooled evaluation and fitting feature extraction only on training data. Champa, Rabbi and Zibran (2024) describe curated phishing email datasets and feature analysis; their collection supplies the inputs for this exploratory benchmark. Their related study on phishing emails escaping detection provides context for examining failure rather than reporting aggregate accuracy alone. The present work compares evaluation protocols on these historical corpora; it does not establish novelty or replicate the cited studies.
## 2. Data and methods
The input files are CEAS_08, Enron, Ling, Nazario and Nazario_5 from Phishing Email Curated Datasets (DOI below). Subject and body are concatenated, lowercased and whitespace-normalized. Empty texts and conflicting exact-text labels are excluded; exact texts are deduplicated. The pooled split is stratified 80/20 with seed 42. TF-IDF uses unigrams, at most 15,000 features and minimum document frequency 2, fitted on training only. Logistic regression uses max_iter=300 and seed 42; multinomial naive Bayes uses defaults.
Four source holdouts train on the other files, excluding exact matches with the held-out source. Nazario is not separately evaluated. Sensitivity analysis additionally replaces URLs, email addresses and digit sequences with tokens and compares normalized word sequences of at least ten tokens. Matching training rows are removed before refitting. Metrics use supplied label 1 as positive.
## 3. Results
| Pooled model | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.9860 | 0.9830 | 0.9896 | 0.9863 | 0.9986 |
| Naive Bayes | 0.9735 | 0.9827 | 0.9649 | 0.9737 | 0.9969 |

Training: 59,197; test: 14,800. Exact duplicate removal reduced the pooled count by 2,413.
| Held-out source | Test n | Exact train removals | Template removals | LR F1 before → after | NB F1 before → after |
|---|---:|---:|---:|---:|---:|
| CEAS_08 | 38,963 | 298 | 0 | 0.8462 → 0.8462 | 0.8784 → 0.8784 |
| Enron | 29,423 | 0 | 33 | 0.8337 → 0.8324 | 0.6356 → 0.6358 |
| Ling | 2,859 | 0 | 0 | 0.8140 → 0.8140 | 0.7986 → 0.7986 |
| Nazario_5 | 3,050 | 1,850 | 37 | 0.7321 → 0.7311 | 0.4123 → 0.4123 |

## 4. Discussion
Both models perform worse on every source holdout than on the pooled split. Logistic regression has higher F1 on three of four sources; naive Bayes leads on CEAS_08. The additional template exclusions change F1 only slightly in these saved runs. This does not establish that leakage is absent: the normalization heuristic cannot detect all paraphrases, campaign relationships or temporal overlap. Source shift, class prevalence and different training-set sizes may all contribute to the observed gap.
## 5. Limitations and reproducibility
The corpora mix spam and phishing sources; label semantics and upstream rights require further review. The study does not establish real-world phishing detection accuracy. No temporal or campaign-grouped split, confidence intervals, external modern corpus, or Random Forest results are included. Source holdouts are not independent replicates. The reported numbers were transcribed programmatically from saved JSON outputs and checked against the available scripts; a fresh independent rerun was not performed for this manuscript. Conference citation metadata should be checked against publisher records before submission. AI assistance was used in implementation and drafting; the author should review and approve all claims before public release. Raw emails and identifying feature terms should not be redistributed.
## 6. Conclusion
The saved experiments support a cautious descriptive conclusion: pooled random-split scores are substantially higher than source-holdout scores, and the gap persists after the specific template exclusion procedure. Future work should verify labels, use campaign and temporal splits, and evaluate modern independently sourced phishing data.
## References
Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns, 4(9), 100804. https://doi.org/10.1016/j.patter.2023.100804

Champa, A. I., Rabbi, M. F., & Zibran, M. F. (2024). Curated Datasets and Feature Analysis for Phishing Email Detection with Machine Learning. IEEE ICMI.

Champa, A. I., Rabbi, M. F., & Zibran, M. F. (2024). Why Phishing Emails Escape Detection: A Closer Look at the Failure Points. IEEE ISDFS.

Phishing Email Curated Datasets (2023). Zenodo. https://doi.org/10.5281/zenodo.8339691
Code repository: https://github.com/Enriketa1/ai-phishing-detection
