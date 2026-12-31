"""How far each group lies from the human and the AI averages of the paper, on its core features. usage: core.py dir..."""
import sys;sys.path.insert(0,'.')
exec(open('score.py').read().split("if __name__")[0])
import json
pub=pd.read_parquet('repo/data/storyscope_features.parquet'); H=pub[pub.source=='human']; A=pub[pub.source!='human']
C=[('Thematic Explicitness and Moralizing',None),('Moral / Philosophical Weighting',None),('Thematic Unity',None),('Narratorial Thematic Commentary Presence','yes'),('Primary functions of dialogue','philosophical_or_thematic_debate'),('Reference Explicitness','Primarily implicit echoes'),
('Dominant mode of emotional expression','embodied_sensations_and_metaphors'),('Setting as Psychological Mirror',None),('Environmental and Ecological Emphasis',None),('Dominant Sensory Modalities','olfactory'),('Sensory Density',None),('Depth of interior access to characters',None),
('Continuity of the main causal chain',None),('Spatial Granularity Level','ord'),('Agency in Resolution','primarily_protagonist_choice'),('Dominant mode of introducing the central character','external description'),('Integration of Subplots with Theme','no_subplots'),('Mode of resolution of the main event chain','resolved_through_internal'),('Opening Spatial Grounding','ord'),('Pre-Threat Character Investment',None),
('Intertextual Strategy Types','explicit_named'),('Reference Explicitness','Balanced mix'),('Fourth-Wall Permeability','ord'),('Frequency of direct address to the reader','ord'),('Depth of Recontextualization After Surprise',None),('Degree of Chronological Discontinuity',None),('Use of Nonlinear Framing for Delayed Disclosure',None),('Anachrony intensity',None),('Location Variety Scope','ord'),('Dialogue-to-narration proportion',None),('Integration of Subplots with Theme','directly_thematically_parallel'),('Moral Polarity Toward Protagonist','ambivalent'),('Dominant mode of emotional expression','explicit_emotion_labels')]
by={v['name'].lower():(k,v) for k,v in m.items()}
def val(df,n,how):
    k,f=by[n.lower()]; s=df[k]
    if how is None: return pd.to_numeric(s,errors='coerce')
    if how=='ord': vs=[str(x) for x in f['values']]; return s.map(lambda x:vs.index(str(x)) if str(x) in vs else np.nan)
    return s.fillna('').map(lambda x: float(any(p.startswith(how) for p in str(x).split('|')))).astype(float)
g={}
for d in sys.argv[1:]:
    t0=table(d)
    for s in t0.index: g.setdefault((d.split('/')[0],s.rsplit('_',1)[0]),[]).append(t0.loc[[s]])
g={k:pd.concat(v) for k,v in g.items()}; rows=[]
for n,how in C:
    if n.lower() not in by: print('missing',n); continue
    a,b,sd=val(H,n,how).mean(),val(A,n,how).mean(),pd.concat([val(H,n,how),val(A,n,how)]).std()
    rows.append([n[:44]+(f' > {how[:14]}' if how and how!='ord' else ''),round(a,2),round(b,2)]+[round((val(x,n,how).mean()-b)/(a-b),1) for x in g.values()]+[(round(val(x,n,how).mean(),2)) for x in g.values()])
T=pd.DataFrame(rows,columns=['feature','human','ai']+['pos '+'/'.join(k) for k in g]+['val '+'/'.join(k) for k in g])
pd.set_option('display.width',300,'display.max_columns',30,'display.max_rows',50); print(T.to_string(index=False))
P=T.filter(like='pos'); print('\nnearer to human than to AI (of',len(T),'):'); print((P>.5).sum()); print('median position, 0 = AI average, 1 = human average'); print(P.median())
T.to_json('core.json')
