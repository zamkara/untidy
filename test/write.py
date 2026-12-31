"""One prompt, one writer, with or without the skill. usage: write.py out_dir with|without writer ids..."""
import sys,os,subprocess,pathlib,shutil,time,concurrent.futures as cf,pandas as pd
out,cond,writer,*ids=sys.argv[1:]; d=pd.read_parquet('stories_dev.parquet').set_index('prompt_id'); pathlib.Path(out).mkdir(parents=True,exist_ok=True)
SKILL="\n\nFirst read untidy/SKILL.md and the files in untidy/references that it tells you to read, and work the way it says. Do its planning and checking for yourself."
def job(i):
    f=pathlib.Path(out)/f'{writer}_{cond}_{i}.txt'
    if f.exists(): return
    w=pathlib.Path('work')/f'{pathlib.Path(out).name}_{writer}_{cond}_{i}'; w.mkdir(parents=True,exist_ok=True)
    if cond=='with': shutil.copytree('untidy',w/'untidy',dirs_exist_ok=True)
    card=subprocess.run([sys.executable,'untidy/scripts/draw.py','--seed',str(int(i)+len(writer))],capture_output=True,text=True).stdout
    p=d.prompt[int(i)]+(SKILL+"\n\nYou cannot run programs here. The draw from step 2 gave:\n\n"+card if cond=='with' else '')+"\n\nReply with the story only: no title, no notes, no plan."
    t=time.time()
    if writer=='claude': c=['claude','-p','--model','claude-opus-5-6','--tools','Read' if cond=='with' else '','--no-session-persistence','--strict-mcp-config','--safe-mode']
    else: c=['codex','exec','--skip-git-repo-check','--sandbox','read-only','--ephemeral','-']
    r=subprocess.run(c,input=p,capture_output=True,text=True,timeout=560,cwd=w); s=r.stdout.strip()
    print(f.name,len(s.split()),'words',round(time.time()-t),'s',r.stderr[-150:] if len(s)<500 else '')
    if len(s)>1500: f.write_text(s)
with cf.ThreadPoolExecutor(3) as ex: list(ex.map(job,ids))
