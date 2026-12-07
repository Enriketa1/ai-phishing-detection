import pandas as pd, re, json, hashlib, argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--data',default='data');p.add_argument('--out',default='data/phishing_near_audit.json');a=p.parse_args()
names=['CEAS_08','Enron','Ling','Nazario','Nazario_5']; ds={}
def canonical(s):
 s=re.sub(r'https?://\S+|www\.\S+', ' URL ',s)
 s=re.sub(r'\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b',' EMAIL ',s)
 s=re.sub(r'\d+',' NUM ',s)
 return ' '.join(re.findall(r'\w+',s.lower()))
for n in names:
 d=pd.read_csv(Path(a.data)/(n+'.csv'),usecols=['subject','body','label']);d['text']=(d.subject.fillna('')+' '+d.body.fillna('')).str.lower().str.replace(r'\s+',' ',regex=True).str.strip();d=d[d.text!=''].drop_duplicates('text').copy();d['key']=d.text.map(lambda s: hashlib.sha256(canonical(s).encode()).hexdigest() if len(canonical(s).split())>=10 else None);ds[n]=d
res=[]
for n in ['CEAS_08','Enron','Ling','Nazario_5']:
 test=ds[n];train=pd.concat([d for k,d in ds.items() if k!=n]).drop_duplicates('text');train=train[~train.text.isin(test.text)];keys=set(test.key.dropna());hit=train.key.isin(keys);testhit=test.key.isin(set(train.key.dropna()));res.append(dict(held_out=n,train_after_exact=len(train),test=len(test),additional_train_matches=int(hit.sum()),test_matches=int(testhit.sum())))
Path(a.out).write_text(json.dumps(res,indent=2));print(json.dumps(res,indent=2))
