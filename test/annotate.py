"""Reads each story once with the paper's own feature definitions and rules, all dimensions in one call. usage: annotate.py out_dir file..."""
import json,subprocess,sys,os,pathlib,concurrent.futures as cf,time
tax=json.load(open('repo/data/taxonomy.json'))['feature_taxonomy']
READER=os.environ.get('READER','claude-haiku-5-5'); out=pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True,parents=True)
tpl=open('repo/storyscope/prompts/feature_application.md').read()
lines=[];ids=[]
for d in tax.values():
    lines.append(f"\n## {d['dimension_name']}\n{d.get('dimension_description','')}")
    for f in (f for a in d['aspects'].values() for f in a['features']):
        ids.append(f['id']); lines.append(f"**{f['id']}** [{f['type']}]: {f['question']}\n  → Values: "+", ".join(map(str,f['values']))+(f"\n  → Condition: {f['condition']}" if f.get('condition') else ''))
def prompt(text):
    p=tpl
    for a,b in {'{dimension_name_lower}':'narrative','{dimension_name}':'the narrative','{dimension_description}':'all ten dimensions below','{features_block}':"\n".join(lines),'{example_feature_id_1}':ids[0],'{example_feature_id_2}':ids[1],'{story_text}':text}.items(): p=p.replace(a,b)
    return p
def ask(p):
    if READER.startswith('claude'): c=['claude','-p','--model',READER,'--tools','','--no-session-persistence','--strict-mcp-config','--disable-slash-commands']
    else: c=['codex','exec','--skip-git-repo-check','--sandbox','read-only','--ephemeral','-']
    r=subprocess.run(c,input=p,capture_output=True,text=True,timeout=400,cwd='empty'); return r.stdout or r.stderr
def job(path):
    f=out/f"{pathlib.Path(path).stem}.all.json"
    if f.exists(): return
    r=''
    try:
        r=ask(prompt(open(path).read())); j=json.loads(r[r.index('{'):r.rindex('}')+1]); got={i:j[i] for i in ids if i in j}
        print(f.name,len(got),'of',len(ids)); f.write_text(json.dumps(got))
    except Exception as e: print('FAILED',f.name,repr(e)[:80],r[-200:])
t=time.time()
with cf.ThreadPoolExecutor(int(os.environ.get('JOBS','3'))) as ex: list(ex.map(job,sys.argv[2:]))
print(round(time.time()-t),'s')
