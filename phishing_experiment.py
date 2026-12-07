import pandas as pd, json, re
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,confusion_matrix
files=['CEAS_08','Enron','Ling','Nazario','Nazario_5']
d=pd.concat([pd.read_csv(Path('data')/(n+'.csv'),usecols=['subject','body','label']).assign(source=n) for n in files],ignore_index=True)
d['text']=(d.subject.fillna('')+' '+d.body.fillna('')).str.lower().str.replace(r'\s+',' ',regex=True).str.strip(); d=d[d.text!='']; before=len(d); conflicts=d.groupby('text').label.transform('nunique')>1; c=int(conflicts.sum());d=d[~conflicts].drop_duplicates('text'); a,b=train_test_split(d,test_size=.2,random_state=42,stratify=d.label);v=TfidfVectorizer(ngram_range=(1,1),max_features=15000,min_df=2); x=v.fit_transform(a.text);y=v.transform(b.text);r={'raw':76410,'nonempty':before,'conflicting_rows':c,'unique':len(d),'train':len(a),'test':len(b),'models':{}}
for n,m in [('Logistic Regression',LogisticRegression(max_iter=300,random_state=42)),('Naive Bayes',MultinomialNB())]:
 m.fit(x,a.label);p=m.predict(y);r['models'][n]={'accuracy':accuracy_score(b.label,p),'precision':precision_score(b.label,p),'recall':recall_score(b.label,p),'f1':f1_score(b.label,p),'auc':roc_auc_score(b.label,m.predict_proba(y)[:,1]),'confusion':confusion_matrix(b.label,p).tolist()}
Path('data/phishing_results.json').write_text(json.dumps(r,indent=2));print(json.dumps(r,indent=2))
