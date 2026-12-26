"""Same tasks and checks in the OpenCode agent, models through OpenRouter.
usage: python3 run_opencode.py REPEATS WORKERS BUDGET_USD MODEL...   (appends to results/opencode.jsonl; finished cells are skipped)"""
import json,os,subprocess,sys,tempfile,random,shutil,concurrent.futures as cf,threading,time
A=sys.argv[1:]; sys.argv=["run_claude_code.py"]
from tasks import T as T1
from tasks2 import T as T2
from run_claude_code import CHK,FN,END,norm
T={**T1,**T2}; HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"results","opencode.jsonl"); LOCK=threading.Lock()
KEY=os.environ["OPENROUTER_API_KEY"]
WARM=os.environ["OC_CACHE"]  # any empty folder
CFG={"$schema":"https://opencode.ai/config.json","share":"disabled","autoupdate":False,"permission":{"external_directory":"deny","webfetch":"deny","websearch":"deny","bash":{"*":"deny","python3 *":"allow","python *":"allow","ls*":"allow","cat *":"allow"}}}
def cell(m,t,l,r):
    with tempfile.TemporaryDirectory(prefix="fin_") as d, tempfile.TemporaryDirectory(prefix="chk_") as c, tempfile.TemporaryDirectory(prefix="och_") as h:
        env={k:v for k,v in os.environ.items() if k in("PATH","LANG","TMPDIR","SHELL","USER")}; env.update(HOME=h,OPENROUTER_API_KEY=KEY)
        for x in("CONFIG","DATA","STATE","CACHE"): env[f"XDG_{x}_HOME"]=f"{h}/{x}"; os.makedirs(f"{h}/{x}/opencode")
        env["XDG_CACHE_HOME"]=WARM  # shared, holds only the model list; without it some runs start before the list has loaded
        json.dump({**CFG,"provider":{"openrouter":{"npm":"@openrouter/ai-sdk-provider","models":{m:{"name":m,"tool_call":True}}}}},open(h+"/CONFIG/opencode/opencode.json","w"))
        t0=time.time()
        try: p=subprocess.run(["opencode","run","--standalone","--auto","--format","json","-m","openrouter/"+m,T[t][l]+END[l]],stdin=subprocess.DEVNULL,capture_output=True,text=True,cwd=d,env=env,timeout=420)
        except subprocess.TimeoutExpired: return dict(model=m,task=t,lang=l,rep=r,status="timeout",ok=[False]*len(T[t]["inputs"]),cost=0)
        ev=[]
        for x in p.stdout.splitlines():
            try: ev.append(json.loads(x))
            except Exception: pass
        fin=[e["part"] for e in ev if e.get("type")=="step_finish"]; er=[e for e in ev if e.get("type")=="error"]
        if er or not fin: return dict(err=(json.dumps(er)+p.stderr)[-400:])
        text="\n".join(e["part"].get("text","") for e in ev if e.get("type")=="text")
        open(c+"/chk.py","w").write(CHK); open(c+"/in.txt","w").write(repr(T[t]["inputs"]))
        try:
            q=subprocess.run([sys.executable,c+"/chk.py",FN.get(t,t),c+"/in.txt"],capture_output=True,text=True,cwd=d,timeout=30); got=json.loads(q.stdout.split("@@")[-1]) if "@@" in q.stdout else None
        except subprocess.TimeoutExpired: got=None
        ok=[]
        for a,g in zip(T[t]["inputs"],got or [None]*len(T[t]["inputs"])):
            try: ok.append(norm(eval(g))==norm(T[t]["ref"](*a)))
            except Exception: ok.append(False)
        f=d+"/solution.py"; src=open(f).read() if os.path.exists(f) else None
        tk=[x.get("tokens",{}) for x in fin]
        return dict(model=m,task=t,lang=l,rep=r,status="ok" if got else ("no file" if src is None else "does not load"),ok=ok,got=got,steps=len(fin),ms=int(1000*(time.time()-t0)),cost=sum(x.get("cost") or 0 for x in fin),out=sum((x.get("output") or 0)+(x.get("reasoning") or 0) for x in tk),reply=text,code=src)
if __name__=="__main__":
    n,w,b=int(A[0]),int(A[1]),float(A[2]); M=A[3:]; rows=[json.loads(x) for x in open(OUT)] if os.path.exists(OUT) else []
    done={(x["model"],x["task"],x["lang"],x["rep"]) for x in rows}; spent=sum(x["cost"] for x in rows); bad={}
    todo=[]
    for r in range(n):
        q=[(m,t,l,r) for m in M for t in T for l in("en","fa","fi") if (m,t,l,r) not in done]; random.Random(r).shuffle(q); todo+=q
    def go(k):
        global spent
        if spent>b or bad.get(k[0],0)>=12: return
        for a in range(4):
            x=cell(*k)
            if "err" not in x: break
            time.sleep(5*(a+1))
        with LOCK:
            if "err" in x: bad[k[0]]=bad.get(k[0],0)+1; print("ERR",k,x["err"][:300],flush=True); return
            spent+=x["cost"]; open(OUT,"a").write(json.dumps(x,ensure_ascii=False)+"\n")
    with cf.ThreadPoolExecutor(w) as ex: list(ex.map(go,todo))
    print("spent",round(spent,2),"errors",bad)
