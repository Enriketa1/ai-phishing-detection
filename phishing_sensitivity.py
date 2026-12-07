import re, hashlib
import pandas as pd, json, argparse
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score
p=argparse.ArgumentParser();p.add_argument('--data',default='data');p.add_argument('--out',default='data/phishing_sensitivity.json');a=p.parse_args()
def canonical(s):
 s=re.sub(r'https?://\S+|www\.\S+', ' URL ',s)
 s=re.sub(r'\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b',' EMAIL ',s)
 s=re.sub(r'\d+',' NUM ',s)
 return ' '.join(re.findall(r'\w+',s.lower()))
ds={}
for n in ['CEAS_08','Enron','Ling','Nazario','Nazario_5']:
 d=pd.read_csv(Path(a.data)/(n+'.csv'),usecols=['subject','body','label']);d['text']=(d.subject.fillna('')+' '+d.body.fillna('')).str.lower().str.replace(r'\s+',' ',regex=True).str.strip();ds[n]=d[['text','label']].query('text != ""')
allrows=pd.concat(ds.values());bad=set(allrows.loc[allrows.groupby('text').label.transform('nunique')>1,'text']);res=[]
for held in ['CEAS_08','Enron','Ling','Nazario_5']:
 test=ds[held];test=test[~test.text.isin(bad)].drop_duplicates('text');train=pd.concat([d for n,d in ds.items() if n!=held]);train=train[~train.text.isin(bad)].drop_duplicates('text');overlap=int(train.text.isin(test.text).sum());train=train[~train.text.isin(test.text)];keys=set(test.text.map(canonical));keys={k for k in keys if len(k.split())>=10};hit=train.text.map(canonical).isin(keys);removed=int(hit.sum());train=train[~hit];v=TfidfVectorizer(max_features=15000,min_df=2);x=v.fit_transform(train.text);y=v.transform(test.text);r={'held_out':held,'train':len(train),'test':len(test),'overlap_removed':overlap,'template_removed':removed,'models':{}}
 for name,m in [('LR',LogisticRegression(max_iter=300,random_state=42)),('NB',MultinomialNB())]:
  m.fit(x,train.label);pred=m.predict(y);r['models'][name]={'accuracy':accuracy_score(test.label,pred),'precision':precision_score(test.label,pred,zero_division=0),'recall':recall_score(test.label,pred,zero_division=0),'f1':f1_score(test.label,pred,zero_division=0),'auc':roc_auc_score(test.label,m.predict_proba(y)[:,1])}
 res.append(r);Path(a.out).write_text(json.dumps(res,indent=2));print(held,r,flush=True)
