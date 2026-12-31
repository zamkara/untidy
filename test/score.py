"""The paper's binary narrative model on what annotate.py kept. usage: score.py dir..."""
import sys; sys.path.insert(0,'repo')
import json,pathlib,pandas as pd,numpy as np
from xgboost import XGBClassifier
from storyscope.utils.feature_encoder import *
t=load_taxonomy('repo/data/taxonomy.json'); m=build_feature_type_map(t)
def model(name,s):
    c=XGBClassifier(); c.load_model(f'repo/data/models/{name}.json'); return c,get_taxonomy_feature_ids(t,s)
def table(d):
    rows={}
    for f in sorted(pathlib.Path(d).glob('*.json')):
        s=f.name.rsplit('.',2)[0]; r=rows.setdefault(s,{})
        for k,v in json.load(open(f)).items(): r[k]='|'.join(map(str,v)) if isinstance(v,list) else str(v)
    df=pd.DataFrame.from_dict(rows,orient='index'); 
    for i in m:
        if i not in df: df[i]=None
    return df.where(df.notna(),None)
def score(df,name='binary_narrative',s='narrative'):
    c,ids=model(name,s); X,cols=encode_features(df,ids,m,'multi_hot'); return c.predict_proba(pd.DataFrame(X,columns=cols))
if __name__=='__main__':
    for d in sys.argv[1:]:
        df=table(d); p=score(df)[:,1]; q=score(df,'binary_full','full')[:,1]
        for a,b,c in zip(df.index,p,q): print(f'{d:12} {a:28} narrative {b:.4f} margin {np.log(b/(1-b)):+.1f}   with style {c:.4f}')
